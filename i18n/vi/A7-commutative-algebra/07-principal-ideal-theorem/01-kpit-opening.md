---
title: "Cần bao nhiêu phương trình"
source: content/A7-commutative-algebra/07-principal-ideal-theorem/01-kpit-opening.md
source_hash: "84fcffbc"
translator: agent
reviewed_by: ""
---

Trong không gian, một phương trình đa thức $f(x, y, z) = 0$ xác định một mặt, và hai phương trình thường xác định một đường cong. Một đường cong cho trước cần bao nhiêu phương trình? Một đường thẳng cần hai. Chương này chứng tỏ rằng trên một trường đóng đại số, không bao giờ xác định được một đường cong bằng ít hơn hai phương trình. Hơn nữa, có những đường cong cần nhiều hơn hai phần tử sinh cho iđêan của chúng. Trên $\mathbb{R}$ điều này sai: chỉ một phương trình $x^2 + y^2 = 0$ đã xác định một đường thẳng trong không gian. Định lý nói về các iđêan nguyên tố, và dù vậy iđêan nguyên tố $(x^2 + y^2)$ vẫn có độ cao $1$.

## Đường bậc ba xoắn

Cho $k$ là một trường. Đường bậc ba xoắn là đường cong $C$ trong không gian xạ ảnh $\mathbb{P}^3$ gồm các điểm
$$ (x : y : z : w) = (s^3 : s^2 t : s t^2 : t^3) . $$ {#eq:kpit-cubic}
Các điểm của nó thỏa mãn ba phương trình bậc hai, là các định thức con cấp $2 \times 2$ của một ma trận:
$$ \begin{pmatrix} x & y & z \\ y & z & w \end{pmatrix} , \qquad xz - y^2 = 0 , \quad xw - yz = 0 , \quad yw - z^2 = 0 . $$ {#eq:kpit-minors}
Mục @sec:kpit-examples chứng minh rằng ba dạng bậc hai này sinh ra một iđêan nguyên tố $\mathfrak{P}$. Khi $k$ vô hạn, $\mathfrak{P}$ là iđêan gồm mọi đa thức triệt tiêu trên nón trên $C$. Hai trong số chúng là chưa đủ. Hai mặt $xz = y^2$ và $yw = z^2$ cắt nhau theo $C$ cùng với đường thẳng $L$ cho bởi $y = z = 0$ (@fig:kpit-opening). Thật vậy, trong bản đồ $w = 1$, phương trình thứ hai cho $y = z^2$, và khi đó phương trình thứ nhất thành $z(x - z^3) = 0$. Với $z \neq 0$ đây là điểm $(z^3 : z^2 : z : 1)$ của $C$, và với $z = 0$ đây là một điểm của $L$. Với $w = 0$, phương trình thứ hai cho $z = 0$ và phương trình thứ nhất cho $y = 0$. Đó là điểm $(1 : 0 : 0 : 0)$, điểm này nằm trên cả hai.

## Hai con số

Mỗi iđêan có hai con số gắn với nó. Một là số phần tử sinh ít nhất. Số kia là độ cao của nó, tức độ cao nhỏ nhất của một iđêan nguyên tố chứa nó. Về mặt hình học, độ cao là đối chiều của tập không điểm. Với $\mathfrak{P}$, nón trên $C$ trong $k^4$ là một mặt, nên đối chiều là $4 - 2 = 2$. Thế nhưng $\mathfrak{P}$ cần ba phần tử sinh.

Định lý độ cao Krull so sánh hai con số này. Một iđêan nguyên tố tối tiểu trên một iđêan có $n$ phần tử sinh thì có độ cao không quá $n$. Vậy trên một trường đóng đại số, $n$ phương trình không bao giờ xác định một tập khác rỗng có đối chiều lớn hơn $n$. Đường bậc ba xoắn cho thấy không có định lý đảo nào đúng cho chính iđêan. Một định lý đảo yếu hơn thì đúng: theo @thm:kpit-converse, $\mathfrak{P}$ là tối tiểu trên một iđêan nào đó có hai phần tử sinh. Trên một trường đóng đại số, hai phương trình thậm chí xác định $C$ như một tập hợp, như mục @sec:kpit-examples chứng minh.

Mục @sec:kpit-avoidance chứng minh tính tránh nguyên tố và định nghĩa độ cao của một iđêan. Mục @sec:kpit-principal chứng minh định lý iđêan chính, và mục @sec:kpit-height mở rộng nó cho $n$ phần tử sinh. Mục @sec:kpit-converse chứng minh định lý đảo cho các iđêan nguyên tố, và mục @sec:kpit-consequences rút ra hai hệ quả, một tiêu chuẩn phân tích duy nhất và đẳng thức $\dim A[x] = \dim A + 1$. Mục @sec:kpit-examples xét đường bậc ba xoắn và vành có chiều vô hạn của Nagata, và mục @sec:kpit-fibres chặn chiều của một vành bởi các thớ của nó.

::: check chk:kpit-opening
1. Kiểm tra rằng các điểm của @eq:kpit-cubic thỏa mãn ba phương trình của @eq:kpit-minors.
2. Chứng tỏ rằng đường thẳng $y = z = 0$ nằm trên các mặt bậc hai $xz = y^2$ và $yw = z^2$, và nó cắt mặt bậc hai $xw = yz$ tại hai điểm.
:::
