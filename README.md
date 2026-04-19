# Fracpiler
clearly I did not think of a better name, but anyway here is another FRACTRAN-based programming language

## The Programming Language
```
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
```

I'll let my divmod program explain itself.

## Known Issues
- The system has a limited amount of primes available (I will add prime generation later)
