import {useNavigate} from "react-router-dom";


function Home(){


const navigate = useNavigate();



return(

<div className="container mt-5">


<div className="card shadow p-5 text-center">


<h1>
Face Attendance System
</h1>


<p className="text-muted">
Smart AI based attendance
</p>



<button

className="btn btn-primary mt-3"

onClick={()=>navigate("/register")}

>

Register Employee

</button>




<button

className="btn btn-success mt-3"

onClick={()=>navigate("/attendance")}

>

Verify Attendance

</button>




<hr className="mt-5"/>



<button

className="btn btn-link"

onClick={()=>navigate("/admin")}

>

Admin Access

</button>



</div>


</div>


)


}


export default Home;