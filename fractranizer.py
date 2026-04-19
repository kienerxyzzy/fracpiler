#FRACPILER(TM) Version 0
#Syntax:

#@var (defines new variable: var)
#@var Input message (defines a new variable whose input is get from.)
#Due to the nature of the encoding used, variables can not go negative.
#Also, all input must be acquired from program startup.
##state (defines a new state: state)
#x3>0 x2+1 ->newstate (if x3>0 then increment x2 by 1,then jump to newstate)

inputs=dict()
outputs=dict()
states=dict()
currstate=""
symbols=[]#Represents variables *or* states. Will be turned into primes later.
compiled=[]

#Computes X*Y
#No halting condition, but if none of the states' commands can actually be ran, it halts.
#You can add a dedicated "halt" state at the end of the program.
code="""
/FRAC-MINSKY is a programming language that compiles directly into FRACTRAN,
/(the Conway PRIMEGAME one, not the other one)
/inspired by Minsky's register machines.
/By the way, slashes denote comments. A comment line cannot contain code.
/This code divides A by B, outputting the remainder and quotient.
@A Number to be divided
@B Number to by divided by
@R
@Q
$R Remainder
$Q Quotient
/@ is variable creation and input
/$ is output
/because output was added later during development

#divloop
B>0 A>0 B-1 A-1 R+1 ->divloop
A>0 ->recover_B

/At this point R already has the correct remainder
->_
#recover_B
R>0 R-1 B+1 ->recover_B
Q+1 ->divloop

#_
/no more to run, program halts
/but might as well clear the regs to make the result a bit easier to read
B>0 B-1 ->_

/And by the way, the compiler works!
/19/23 38/17 11/13 65/66 17/22 1/11 69/95 77/19 1/3
/Input: 2^a*3^b*11
/Output: 5^r*7^q
"""
initial_state="divloop"

csi=0
def temp_state_id():
  global symbols,csi#These intermediate states are required to test a number *and* increment it at the same time.
  #This is because Fractran fractions must always be in their lowest form.
  csi+=1
  symbols.append(str(csi)+"_temp")
  return str(csi)+"_temp"
code=code.split("\n")
for line in code:
  if(len(line.strip())==0):continue
  if line[0]=="/":continue
  elif line[0]=="@":
    varname=line.split()[0][1:]
    varinp=" ".join(line.split()[1:])
    symbols.append(varname+"_var")
    if(varinp!=""):
      inputs[varname]=varinp
  elif line[0]=="$":
    varname=line.split()[0][1:]
    varinp=" ".join(line.split()[1:])
    outputs[varname]=varinp
  elif line[0]=="#":
    statename=line[1:]
    if statename!="_":
      symbols.append(statename+"_state")
    currstate=statename
  else:
    cmparr=dict()
    modarr=dict()
    #the real command of the compiler
    statename="_"
    for token in line.split():
      #print(token)
      if token[:2]=="->":
        statename=token[2:]
      elif (temp:=token.find("+"))!=-1:
        left=token[:temp]
        right=int(token[temp+1:])
        modarr[left+"_var"]=right
      elif (temp:=token.find("-"))!=-1:
        left=token[:temp]
        right=int(token[temp+1:])
        modarr[left+"_var"]=-right
      elif (temp:=token.find(">="))!=-1:
        left=token[:temp]
        right=int(token[temp+1:])
        cmparr[left+"_var"]=right
      elif (temp:=token.find(">"))!=-1:
        left=token[:temp]
        right=int(token[temp+1:])
        right+=1
        cmparr[left+"_var"]=right
      
    for k,v in cmparr.items():
      modarr[k]=modarr.get(k,0)+v
      if modarr[k]<0:
        raise Exception("Attempted to subtract more than comparison would allow.")
    cmparr[currstate+"_state"]=1
    if statename=="_":pass
    else:
      modarr[statename+"_state"]=1
    #print(cmparr, modarr)#At this stage, cmparr represents the numerator, while modarr represents the denominator.
    intermid=dict()
    temp=dict()
    for k,v in cmparr.items():
      temp[k]=-v
    for k,v in modarr.items():
      if k in cmparr and v!=0:
        intermid[k]=v
      elif k not in cmparr:
        temp[k]=v
      else:pass
    if len(intermid)>0:
      interstate=temp_state_id()
      intermid[interstate]=-1
      intermid[statename+"_state"]=1
      compiled.insert(0,intermid)
      temp[interstate]=1
      if(temp[statename+"_state"]>0):
        temp[statename+"_state"]=0
      
    compiled.append(temp)
#compiles code into primes
primes=[2,3,5,7,11,13,17,19,23,29,31,37,41]#for now
for line in compiled:
  num,den=1,1
  for k,v in line.items():
    if k!="__state":
      prime=primes[symbols.index(k)]
    else:
      prime=1
    if(v>0):
      num*=prime**v
    else:
      den*=prime**(-v)
  print(num,"/",den,sep="",end=" ")
coeff=primes[symbols.index(initial_state+"_state")]
S=""
for k,v in inputs.items():
  prime=primes[symbols.index(k+"_var")]
  if v[0]=="#":coeff*=(prime**int(v[1:]))
  else: S+=f"*{prime}^input('{v}')"
S=str(coeff)+S
print("Input:",S)
S=""
for k,v in outputs.items():
  prime=primes[symbols.index(k+"_var")]
  S+=f"*{prime}^output('{v}')"
print("Output (assuming program halts):",S[1:],", multiplied by any values left during internal computing.")
