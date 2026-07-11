import {useEffect,useState} from "react";
import api from "../api/api";
import {useNavigate} from "react-router-dom";


function Dashboard(){


const navigate=useNavigate();


const [employees,setEmployees]=useState(0);
const [attendance,setAttendance]=useState(0);



useEffect(()=>{


api.get("/employees/")
.then(res=>{

setEmployees(
res.data.length
)

});



api.get("/attendance/")
.then(res=>{

setAttendance(
res.data.length
)

});


},[])



return(


<div className="container mt-4">


<h2>
Admin Dashboard
</h2>



<div className="row mt-4">



<div className="col-md-6">


<div className="card shadow p-4 text-center">


<h3>
{employees}
</h3>

<p>
Total Employees
</p>


</div>


</div>




<div className="col-md-6">


<div className="card shadow p-4 text-center">


<h3>
{attendance}
</h3>

<p>
Attendance Records
</p>


</div>


</div>


</div>





<div className="mt-4">


<button

className="btn btn-primary me-2"

onClick={()=>navigate("/employees")}

>

Manage Employees

</button>




<button

className="btn btn-success"

onClick={()=>navigate("/view-attendance")}

>

Attendance

</button>



</div>




</div>


)


}


export default Dashboard;