import {useState} from "react";
import api from "../api/api";


function Login(){


const [username,setUsername]=useState("");
const [password,setPassword]=useState("");



const login=async()=>{


try{


const res=await api.post(
"/auth/login",
{
username,
password
}
);



localStorage.setItem(
"token",
res.data.access_token
);



window.location="/dashboard";


}

catch{

alert("Wrong admin credentials");

}


}



return(


<div className="container mt-5">


<div className="card shadow p-4 mx-auto"
style={{maxWidth:"400px"}}>


<h3 className="text-center">
Admin Login
</h3>


<input

className="form-control mt-3"

placeholder="Username"

onChange={
e=>setUsername(e.target.value)
}

/>


<input

className="form-control mt-3"

type="password"

placeholder="Password"

onChange={
e=>setPassword(e.target.value)
}

/>


<button

className="btn btn-primary w-100 mt-4"

onClick={login}

>

Login

</button>


</div>


</div>


)


}


export default Login;