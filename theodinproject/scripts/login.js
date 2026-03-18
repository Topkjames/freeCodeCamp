document.addEventListener('DOMContentLoaded', function(){
  const form = document.getElementById('login-form');
  const email = document.getElementById('email');
  const password = document.getElementById('password');
  const remember = document.getElementById('remember');
  const errorMsg = document.getElementById('error-msg');

  function showError(msg){
    errorMsg.textContent = msg;
  }

  function validateEmail(value){
    return /\S+@\S+\.\S+/.test(value);
  }

  form.addEventListener('submit', function(e){
    e.preventDefault();
    errorMsg.textContent = '';

    const em = email.value.trim();
    const pw = password.value;

    if(!em || !validateEmail(em)){
      showError('Please enter a valid email address.');
      email.focus();
      return;
    }

    if(!pw || pw.length < 6){
      showError('Please enter a password (min 6 characters).');
      password.focus();
      return;
    }

    if(remember.checked){
      try{ localStorage.setItem('srw_remember_email', em); }catch(e){}
    } else {
      try{ localStorage.removeItem('srw_remember_email'); }catch(e){}
    }

    // Demo success handling — replace with real auth integration
    alert('Signed in (demo): ' + em);
    // Optionally redirect to dashboard (example):
    // window.location.href = '/dashboard.html';
  });

  // hydrate email if stored
  try{
    const stored = localStorage.getItem('srw_remember_email');
    if(stored){ email.value = stored; remember.checked = true; }
  }catch(e){}
});
