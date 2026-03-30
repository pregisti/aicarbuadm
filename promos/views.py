from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from . import models, forms, serializers
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics



class PromoListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = models.PromoCampaign
    template_name = 'promo_list.html'
    context_object_name = 'promos'
    paginate_by = 10  #aqui temos a quantidade de registros por página, somente no list porque os demais tratarão de apenas 1 registro por página (create, delete e update)
                      #porém, além de determinar quantos registros por página vc quer, que é feito na view, você precisa incluir (include), o componente no HTML, logo após o table
    permission_required = 'promos.view_promo'

    # aqui estamos sobrescrevendo o método queryset, para que possamos incluir um filtro de marcas na tela html
    # estamos filtrando por name
    def get_queryset(self):
        queryset = super().get_queryset()
        plate = self.request.GET.get('name') #captura por name que vir na requisição

        if plate:
            queryset = queryset.filter(name__icontains='name') #ignora case sensitive, semelhante a like no sql

        return queryset
    
class PromoCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = models.PromoCampaign
    template_name = 'promo_create.html'
    form_class = forms.PromoForm #para enviar dados para o servidor, inclusão por excemplo, precisamos criar um form, então aqui liga com o form que será o input de dados
    success_url = reverse_lazy('promo_list') #após registrar/gravar, redireciona para a url de name=brand_list
    permission_required = 'promoss.add_promo'

class PromoDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = models.PromoCampaign
    template_name = 'promo_detail.html'
    permission_required = 'promos.view_promo'

class PromoUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = models.PromoCampaign
    template_name = 'promo_update.html'
    form_class = forms.PromoForm
    success_url = reverse_lazy('promo_list')
    permission_required = 'promos.change_promo'

class PromoDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    #delete não tem form porque não há alterações em dados ou input, somente exclusão da informação selecionada
    model = models.PromoCampaign
    template_name = 'promo_delete.html'
    success_url = reverse_lazy('promo_list')
    permission_required = 'promos.delete_promo'
    

class PromoCreateListAPIView(generics.ListCreateAPIView):
    queryset = models.PromoCampaign.objects.all()
    serializer_class = serializers.PromoSerializer

class PromoRetrieveUpdateDestroyApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.PromoCampaign.objects.all()
    serializer_class = serializers.PromoSerializer
    lookup_field = 'number'  # 👈 define que o campo de busca na URL é 'number'