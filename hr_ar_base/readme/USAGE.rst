#. Go to *Employees > Employees* and open an employee.
#. On the *Personal* tab, under *Citizenship*, fill in the **CUIT/CUIL**
   field.
#. The value is validated and normalized (dashes/spaces removed) on
   save. An invalid CUIT/CUIL blocks saving with an error.
#. If another employee in the same company already has the same
   CUIT/CUIL (including archived employees), a warning is shown, but
   saving is still allowed.

File number
-----------

#. Go to *Employees > Employees* and open an employee.
#. On the *Work* tab, fill in the **File number** field (whole number).
   Leave it empty if the employee has none.
#. Saving is blocked if another employee of the same company (active or
   archived) already has that file number, or if the number is negative.
#. To search by file number, type it in the search bar and pick
   *Search File number*.
#. To show it in the employees list, enable the *File number* column from
   the optional columns menu.
