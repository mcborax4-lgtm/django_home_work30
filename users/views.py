from rest_framework import viewsets, generics
from rest_framework.filters import OrderingFilter
from rest_framework.permissions import AllowAny, IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import User, Payment
from .serializers import UserSerializer, PaymentSerializer, RegisterSerializer
from .filters import PaymentFilter
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .services import create_stripe_product, create_stripe_price, create_stripe_session
from materials.models import Course


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]  # доступно без авторизации


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = PaymentFilter
    ordering_fields = ['payment_date']


class PaymentCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        course = Course.objects.get(pk=pk)

        # Создаём продукт, цену и сессию в Stripe
        product_id = create_stripe_product(course.title)
        price_id = create_stripe_price(product_id, amount=5000)  # 5000 рублей
        session_id, payment_url = create_stripe_session(price_id)

        # Сохраняем платёж в базе
        Payment.objects.create(
            user=request.user,
            course=course,
            amount=5000,
            payment_method='transfer',
            payment_date=request.data.get('payment_date', __import__('django.utils.timezone', fromlist=['timezone']).timezone.now().date()),
            stripe_session_id=session_id
        )

        return Response({'payment_url': payment_url}, status=status.HTTP_200_OK)