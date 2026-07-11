import {useState} from "react";
import api from "../api/api";


function RegisterEmployee(){


const [id,setId]=useState("");
const [name,setName]=useState("");
const [files,setFiles]=useState([]);



const register=async()=>{


const form=new FormData();



form.append(
"employee_id",
id
);


form.append(
"name",
name
);



for(let file of files){

form.append(
"files",
file
);

}



const res=await api.post(

"/employees/register",

form

);



alert(res.data.message);



}




return(


<div className="container mt-4">


<div className="card shadow p-4">


<h2>
Register Employee
</h2>



<input

className="form-control mt-3"

placeholder="Employee ID"

onChange={
e=>setId(e.target.value)
}

/>



<input

className="form-control mt-3"

placeholder="Name"

onChange={
e=>setName(e.target.value)
}

/>



<input

className="form-control mt-3"

type="file"

multiple

onChange={
e=>setFiles(e.target.files)
}

/>



<button

className="btn btn-primary mt-3"

onClick={register}

>

Register

</button>



</div>


</div>


)


}


export default RegisterEmployee;