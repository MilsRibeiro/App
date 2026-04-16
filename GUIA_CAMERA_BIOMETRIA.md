# Guia de Uso - Câmera e Biometria

## 📱 Integrado no seu APK

Seus APKs agora possuem suporte nativo para:
- **Câmera**: Tirar fotos e selecionar da galeria
- **Biometria**: Login com fingerprint ou reconhecimento facial

---

## 🎥 Como Usar Câmera

### Tirar foto com câmera
```javascript
const fotoBase64 = await window.milsaudeCamera.tirarFoto();
if (fotoBase64) {
  console.log('Foto capturada!');
  // Enviar para backend
}
```

### Selecionar foto da galeria
```javascript
const fotoBase64 = await window.milsaudeCamera.selecionarFoto();
if (fotoBase64) {
  console.log('Foto selecionada!');
  // Usar foto
}
```

### Gravar treino com foto
```javascript
await window.milsaudeCamera.gravarTreinoComFoto(
  treinoId,
  'Supino Horizontal'
);
```

---

## 👆 Como Usar Biometria

### Verificar se biometria está disponível
```javascript
const disponivel = await window.milsaudeBiometria.verificarBiometria();
if (disponivel) {
  console.log('Biometria disponível!');
  // Mostrar botão de login biométrico
}
```

### Autenticar com biometria
```javascript
const autenticado = await window.milsaudeBiometria.autenticarComBiometria();
if (autenticado) {
  console.log('Usuario autenticado com sucesso!');
  // Conceder acesso
}
```

### Login rápido com biometria
```javascript
const sucesso = await window.milsaudeBiometria.loginComBiometria();
if (sucesso) {
  // Usuario fez login com biometria
  // Redirecionar para dashboard
}
```

---

## 🔧 Exemplos Práticos

### Exemplo 1: Botão "Tirar Foto do Treino"
No seu HTML do dashboard, adicione:

```html
<button onclick="gravarTreinoFoto()">📸 Foto do Treino</button>

<script>
async function gravarTreinoFoto() {
  const fotoBase64 = await window.milsaudeCamera.tirarFoto();
  if (fotoBase64) {
    const token = localStorage.getItem('ALUNO_AUTH_TOKEN');
    const email = localStorage.getItem('ALUNO_USER_EMAIL');
    
    // Enviar para seu backend
    const resposta = await fetch('https://seu-backend.com/salvar-foto', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify({
        email,
        foto: fotoBase64,
        data: new Date()
      })
    });
    
    if (resposta.ok) {
      alert('✅ Foto do treino salva!');
    }
  }
}
</script>
```

### Exemplo 2: Login com Biometria na Tela de Login
```html
<button onclick="loginBiometrico()">👆 Entrar com Biometria</button>

<script>
async function loginBiometrico() {
  const sucesso = await window.milsaudeBiometria.loginComBiometria();
  if (sucesso) {
    // Já redireciona para dashboard
    window.location.href = 'dashboard.html';
  } else {
    alert('❌ Falha na autenticação biométrica');
  }
}
</script>
```

### Exemplo 3: Galeria + Foto
```html
<button onclick="escolherFonte()">Escolher Fonte...</button>

<script>
async function escolherFonte() {
  const opcao = confirm('Tirar foto (OK) ou Galeria (Cancelar)?');
  
  let foto;
  if (opcao) {
    foto = await window.milsaudeCamera.tirarFoto();
  } else {
    foto = await window.milsaudeCamera.selecionarFoto();
  }
  
  if (foto) {
    // Usar foto
    console.log('Foto:', foto.substring(0, 50) + '...');
  }
}
</script>
```

---

## 📋 Permissões Necessárias

As seguintes permissões foram adicionadas ao AndroidManifest.xml:

```xml
<uses-permission android:name="android.permission.CAMERA" />
<uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
<uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />
<uses-permission android:name="android.permission.USE_BIOMETRIC" />
<uses-permission android:name="android.permission.USE_FINGERPRINT" />
```

O Android pedirá permissão ao usuário na primeira vez que usar.

---

## ⚠️ Limitações

| Recurso | iPhone | Android |
|---------|--------|---------|
| Câmera | ✅ Sim | ✅ Sim |
| Galeria | ✅ Sim | ✅ Sim |
| Fingerprint | ✅ Sim | ✅ Sim |
| Face Recognition | ✅ Sim (Face ID) | ✅ Sim (alguns dispositivos) |

---

## 🚀 Próximas Funcionalidades

Em breve você pode adicionar:
1. **Vídeo** - Gravar vídeos dos treinos
2. **GPS** - Rastrear corridas/atividades
3. **Notificações Push** - Lembretes de treinos
4. **Armazenamento Local** - Funcionar offline

Quer implementar alguma delas?