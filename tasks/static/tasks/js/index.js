function get_csrf(){
    const cookies=document.cookie.split(';');
    let csrf_value='';
    for(let i=0;i<cookies.length;++i){
      const cookie=cookies[i].trim();
      if(cookie.startsWith('csrftoken=')){
        csrf_value=decodeURIComponent(cookie.substring('csrftoken'.length + 1));
        break;
      }   
    }
    return csrf_value;
  }

  const tasksContainer=document.getElementById('tasks_container');

  if(tasksContainer){
    tasksContainer.addEventListener('change',async (e)=>{
      const element=e.target;
      if(element.type !== 'checkbox'){
        return;
      }
    
      const csrfToken=get_csrf();
      try{
        const response = await fetch(`/dashboard/tasks/edit-iscompleted/`,{
          method:"POST",
          headers:{
            "Content-type":"application/json",
            "X-CSRFToken":csrfToken
          },
          credentials:"same-origin",
          body: JSON.stringify({
            id:element.id,
            checked:element.checked
          })
        });
        if (!response.ok) throw new Error("Failed to save");
        const data= await response.json();
    
        const elementsToStyle = [
          document.getElementById(`description_${element.id}`),
          document.getElementById(`category_${element.id}`),
          document.getElementById(`date_${element.id}`)
        ];

        if(data.checked){
          elementsToStyle.forEach((elem)=>elem.classList.add("line-through"));
        }
        else{ 
          elementsToStyle.forEach((elem)=>elem.classList.remove("line-through"));
        }
      }
      catch (error){
        element.checked = !element.checked;
        console.error("Error:", error);
      }
    });
  }