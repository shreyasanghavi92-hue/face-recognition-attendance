import {useState} from "react";
import api from "../api/api";
import CameraCapture from "../components/CameraCapture";


function Attendance(){


const [employeeId,setEmployeeId]=useState("");
const [file,setFile]=useState(null);
const [message,setMessage]=useState("");
const [result,setResult]=useState(null);



const handleCapture=(imageFile)=>{

setFile(imageFile);

setMessage("Image captured ✔️");

};



const verifyAttendance=async()=>{


if(!employeeId || !file){

setMessage("Employee ID + face required");

return;

}


try{


const formData=new FormData();

formData.append("employee_id",employeeId);

formData.append("image",file);



const res=await api.post(

"/employees/verify",

formData

);



setResult(res.data);



setMessage(res.data.status==="matched"
? "Attendance Marked ✔️"
: "Face not matched ❌"
);


}

catch(err){


console.log(err);

setMessage("Server error");

}


};



return(


<div className="container mt-4">


<div className="card shadow p-4">


<h2>
Attendance System
</h2>



<input

className="form-control mt-3"

placeholder="Employee ID"

value={employeeId}

onChange={e=>setEmployeeId(e.target.value)}

/>



<hr/>


<CameraCapture onCapture={handleCapture}/>



{file && (

<p className="mt-2">
Captured: {file.name}
</p>

)}



<button

className="btn btn-success mt-3"

onClick={verifyAttendance}

>

Verify & Mark Attendance

</button>



{message && (

<p className="mt-3">

{message}

</p>

)}



{result && result.status==="matched" && (

<div className="alert alert-success mt-3">


<p>Name: {result.name}</p>

<p>Confidence: {result.confidence}</p>

<p>Attendance: {result.attendance}</p>


</div>

)}



</div>


</div>


);


}


export default Attendance;