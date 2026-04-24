document.addEventListener('DOMContentLoaded', function() {
    // Cancel changes button
    const cancelBtn = document.getElementById('cancel-changes');
    if (cancelBtn) {
        cancelBtn.addEventListener('click', function() {
            window.location.reload();
        });
    }
    
    // Password confirmation validation
    const passwordForm = document.querySelector('#changePasswordModal form');
    if (passwordForm) {
        passwordForm.addEventListener('submit', function(e) {
            const newPass = document.getElementById('new_password').value;
            const confirmPass = document.getElementById('confirm_password').value;
            
            if (newPass !== confirmPass) {
                e.preventDefault();
                alert('Las contraseñas no coinciden');
            } else if (newPass.length < 8) {
                e.preventDefault();
                alert('La contraseña debe tener al menos 8 caracteres');
            }
        });
    }
});
