---
title: "Các đường trắc địa tỏa ra nhanh đến mức nào?"
source: content/G8-riemannian-geometry/05-jacobi-fields/01-jac-opening.md
source_hash: "8d39bb45"
translator: agent
reviewed_by: ""
---

Hai đường trắc địa có tốc độ đơn vị xuất phát từ một điểm $p$ và tạo với nhau góc $\varepsilon$. Sau độ dài $r$, chúng cách nhau bao xa?

Trên mặt cầu đơn vị, chúng là $\cos r \, p + \sin r \, v$ và $\cos r \, p + \sin r \, v'$, trong đó $v, v'$ là các vectơ đơn vị tạo với nhau góc $\varepsilon$ (@prop:rgeo-model-geodesics). Trong $\mathbb{R}^3$, khoảng cách giữa hai điểm này là $\sin r \, |v - v'| = 2 \sin r \sin\frac{\varepsilon}{2}$. Dây cung có độ dài này ứng với cung có độ dài $d$ thỏa mãn $\sin \frac{d}{2} = \sin r \sin \frac{\varepsilon}{2}$. Trong mặt phẳng, $\frac{d}{2} = r \sin\frac{\varepsilon}{2}$. Trong $\mathbb{H}^2$, cùng phép tính đó trong $\mathbb{R}^{2,1}$ cho $\sinh\frac{d}{2} = \sinh r \sin\frac{\varepsilon}{2}$. Với $r$ cố định và $\varepsilon \to 0$, ba khoảng cách là
$$ \varepsilon \sin r , \qquad \varepsilon \, r , \qquad \varepsilon \sinh r , $$ {#eq:jac-three}
sai khác một sai số cấp $\varepsilon^3$. Cung của đường tròn bán kính $r$ giữa hai điểm có đúng độ dài này, theo mêtric $dr^2 + \mathrm{sn}_k(r)^2 d\theta^2$ của @eq:rmet-sn (@fig:jac-opening).

Ba hàm $f(r) = \sin r, r, \sinh r$ là nghiệm của cùng một phương trình:
$$ f'' + K f = 0 , \qquad f(0) = 0 , \quad f'(0) = 1 , $$ {#eq:jac-surface}
với độ cong $K = 1, 0, -1$. Theo @thm:geo-jacobi-polar, điều này đúng trên mỗi mặt, với $K$ lấy tại điểm ở khoảng cách $r$. Phương trình nói rằng độ cong dương uốn các đường trắc địa lại gần nhau, và độ cong âm uốn chúng ra xa nhau.

Với số chiều $n \ge 3$, khoảng cách giữa các đường trắc địa gần nhau là một vectơ, vì đường trắc địa thứ hai có thể nằm theo nhiều hướng khác nhau so với đường thứ nhất. Vậy ta cần một phương trình cho một trường vectơ dọc theo một đường trắc địa, và $K$ trở thành một ánh xạ tuyến tính dựng từ $R$.

Các hàm trong @eq:jac-three cũng cho biết ánh xạ $\exp_p$ kéo giãn bao nhiêu một vectơ vuông góc với tia. Vậy các nghiệm mô tả đạo hàm của $\exp_p$, và cùng với nó là mêtric trong tọa độ chuẩn tắc.

::: check chk:jac-opening
1. Hai đường trắc địa trên mặt cầu đơn vị tạo với nhau góc $1^\circ$. Khoảng cách lớn nhất giữa chúng là bao nhiêu, sai khác các số hạng cấp $\varepsilon^3$, và đạt được sau độ dài nào?
2. Trong $\mathbb{H}^2$, hình quạt với $\varepsilon = \frac{1}{100}$ có một cung tròn độ dài $1$ tại một $r$ nào đó. Tính $r$.
3. Hàm $f$ nào là nghiệm của @eq:jac-surface trên một mặt cầu bán kính $a$?
:::
