const password=document.getElementById('password');
const conf_password=document.getElementById('conf_password');
conf_password.addEventListener('input',(e)=>{
    const match_error=document.getElementById('match_error'); 
    if(password.value !== e.target.value){
        match_error.textContent="The two passwords must match."
        return;
    }
    match_error.textContent="";
    return;
});