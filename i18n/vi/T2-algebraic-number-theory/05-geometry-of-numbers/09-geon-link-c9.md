---
title: "Liên kết: cơ sở tốt và cơ sở xấu"
source: content/T2-algebraic-number-theory/05-geometry-of-numbers/09-geon-link-c9.md
source_hash: "6828d536"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của C9 Mật mã học. Các chương sau không phụ thuộc vào nó. Định lý Minkowski nói rằng một dàn có một vectơ ngắn, nhưng nó không nói cách tìm vectơ đó. Trong số chiều nhỏ, điều này dễ, còn trong số chiều lớn, một hệ mã có thể dựa vào nó.

## Các vectơ ngắn trong nhiều chiều {#sec:geon-link-lattices link=C9}

Cho $\Lambda$ là một dàn trong $\mathbb{R}^n$ có đối thể tích $V$. Hình lập phương $\lvert x_i \rvert \leq V^{1/n}$ có thể tích $2^nV$, nên theo @cor:geon-compact nó chứa một vectơ $v \neq 0$ của $\Lambda$. Độ dài của nó nhiều nhất là
$$ \lvert v \rvert \leq \sqrt n \, V^{1/n} . $$ {#eq:geon-short-vector}
Chứng minh đếm các thể tích, và không bước nào của nó tính ra $v$.

Nếu cơ sở được cho, đường đi tới $v$ phụ thuộc vào cơ sở. Dàn của @fig:geon-bases có cơ sở $(2, 1)$, $(-1, 2)$ với một góc vuông, và ở đó có thể đọc ra ngay các vectơ ngắn nhất. Cơ sở $(3, 4)$, $(4, 7)$ che giấu chúng. Cả hai cơ sở cho cùng một dàn, nhưng một cơ sở tốt và cơ sở kia xấu. Với một cơ sở $v_1, \dots, v_n$, số
$$ \frac{\lvert v_1 \rvert \cdots \lvert v_n \rvert}{\operatorname{covol}(\Lambda)} \geq 1 $$
đo điều này. Nó bằng $1$ khi và chỉ khi các vectơ trực giao. Với hai cơ sở của ví dụ, nó là $1$ và $\sqrt{65} = 8.06\ldots$.

Trong mặt phẳng, các bước của @alg:geon-short biến mỗi cơ sở thành một cơ sở tốt, với thương nhiều nhất là $\frac2{\sqrt3}$ (@exr:geon-good-basis). Đó là thuật toán Euclid trong hai chiều, và nó nhanh. Với $n$ lớn, không còn một quy tắc đơn giản nào nói phải trừ vectơ nào khỏi vectơ nào. Các phương pháp đã biết hoặc cần một thời gian tăng theo hàm mũ của $n$, hoặc tìm ra một vectơ có thể dài hơn vectơ ngắn nhất một số lần tăng theo $n$ [@miccianciogoldwasser2002].

Mật mã học dùng sự khác biệt giữa hai loại cơ sở. Người dựng một dàn từ một cơ sở tốt biết các vectơ ngắn. Người chỉ thấy một cơ sở xấu phải tìm chúng. Với $n$ cỡ vài trăm, người ta chưa biết phương pháp nhanh nào cho việc tìm này, kể cả với một máy tính lượng tử [@peikert2016]. Sự an toàn của các hệ thống này là một niềm tin dựa trên kinh nghiệm đó, chứ không phải một định lý.

C9 tiếp tục từ đây. Tập đó giới thiệu dàn đối ngẫu, thuật toán LLL cho một cơ sở đủ tốt với nhiều ứng dụng, và các bài toán khó mà các hệ mã dựa vào. Một số hệ thống trong đó dùng các iđêan trong vành $\mathbb{Z}[\zeta_m]$, và khi đó các dàn là các dàn của @thm:geon-covolume.
