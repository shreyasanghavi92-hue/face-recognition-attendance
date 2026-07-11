import {useEffect,useState} from "react";
import {useNavigate} from "react-router-dom";
import api from "../api/api";


function Employees(){


const [employees,setEmployees]=useState([]);

const navigate = useNavigate();



useEffect(()=>{

loadEmployees();

},[])



const loadEmployees = async()=>{


const res = await api.get(
"/employees/"
);


setEmployees(res.data);


}




const deleteEmployee = async(id)=>{


const confirmDelete =
window.confirm(
"Delete this employee?"
);


if(!confirmDelete)
return;



await api.delete(

`/employees/${id}`

);



loadEmployees();


}





return(


<div className="container mt-4">


<h2>
Employee Management
</h2>



<div className="row mt-4">


{

employees.map(emp=>(


<div

className="col-md-4 mb-4"

key={emp.employee_id}

>


<div className="card shadow p-3">


<h4>

{emp.name}

</h4>



<p>

ID :
{emp.employee_id}

</p>



<div className="d-flex gap-2 flex-wrap">


<button

className="btn btn-warning"

onClick={()=>

navigate(

`/edit/${emp.employee_id}`

)

}

>

Edit

</button>





<button

className="btn btn-danger"

onClick={()=>deleteEmployee(emp.employee_id)}

>

Delete

</button>



</div>



</div>



</div>



))


}



</div>



</div>


)


}


export default Employees;