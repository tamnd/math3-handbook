---
title: Vượt ra ngoài căn thức
source: content/A5-galois-theory/09-quintic/06-quin-beyond.md
source_hash: "69c6a665"
translator: agent
reviewed_by: ""
---

Định lý Abel-Ruffini giới hạn một bộ công cụ: các phép toán trường và căn bậc $n$. Với nhiều công cụ hơn, phương trình bậc năm có thể giải được. Mục này mô tả các cách cổ điển, không kèm chứng minh. Chúng đưa một đa thức bậc năm về một dạng có một tham số, rồi giải dạng đó bằng một hàm mới của một biến.

## Dạng Bring

Một phép thế $y = g(x)$ bởi một đa thức $g$ biến một đa thức thành một đa thức khác có các nghiệm $g(\alpha_i)$. Năm 1683, Tschirnhaus dùng các phép thế như vậy để khử các số hạng khỏi một phương trình. Ý tưởng này cần một sự kiện: đa thức mới có cùng trường phân rã.

::: proposition prop:quin-bring (Phép biến đổi Tschirnhaus giữ nguyên trường phân rã)
Cho $K$ là một trường có đặc số 0, $f \in K[x]$ bất khả quy bậc $n$ với một nghiệm $\alpha$, và $g \in K[x]$. Nếu $\beta = g(\alpha)$ có bậc $n$ trên $K$, thì $K(\beta) = K(\alpha)$, và đa thức tối tiểu của $\beta$ có cùng trường phân rã trên $K$ với $f$.
:::

::: proof
Vì $\beta = g(\alpha)$, ta có $K(\beta) \subseteq K(\alpha)$. Cả hai có bậc $n$ trên $K$, nên chúng bằng nhau theo công thức tháp. Cho $L$ là một trường phân rã của $f$, và $G = \operatorname{Gal}(L/K)$. Đa thức $\prod_{\sigma \in G} (x - \sigma(\beta))$ có hệ số trong $L^G = K$ (@thm:ftgt-fundamental) và có $\beta$ là một nghiệm, nên đa thức tối tiểu $h$ của $\beta$ chia hết nó. Do đó mọi nghiệm của $h$ là $\sigma(\beta) = g(\sigma(\alpha))$ với một $\sigma \in G$ nào đó, và nó nằm trong $L$. Vậy trường phân rã $M$ của $h$ bên trong $L$ thỏa $M \subseteq L$. Áp dụng $\sigma$ vào $K(\beta) = K(\alpha)$ cho $K(\sigma\beta) = K(\sigma\alpha)$, nên $M$ chứa mọi nghiệm $\sigma(\alpha)$ của $f$. Vậy $M = L$.
:::

::: lean prop:quin-bring
:::

::: definition def:quin-bring-form (Dạng Bring)
Một đa thức bậc năm ở **dạng Bring** khi nó là $x^5 + x + a$ với một hằng số $a$.
:::

::: lean def:quin-bring-form
:::

Bring năm 1786 và Jerrard năm 1834 tìm ra một phép thế $y = g(x)$ với $g$ bậc 4 biến mọi đa thức bậc năm thành $y^5 + by + c$. Các hệ số của phép thế đến từ một phương trình bậc hai và một phương trình bậc ba, nên chúng chỉ cần căn bậc hai và căn bậc ba. Một phép co giãn $y = \lambda z$ với $\lambda^4 = b$ khi đó cho $z^5 + z + c/\lambda^5$, đa thức này ở dạng Bring. Các bước này dùng căn thức, nên theo @prop:quin-bring và @thm:quin-abel-ruffini, đa thức bậc năm $x^5 + x + a$ với $a$ là một biến không giải được bằng căn thức. Phần còn lại là một hàm của một biến: nghiệm $B(a)$ của $x^5 + x + a$ gần $-a$ khi $a$ nhỏ, gọi là căn Bring. Với nó và các căn thức, mọi đa thức bậc năm đều giải được.

## Hàm modular và khối hai mươi mặt

Năm 1858, Hermite giải dạng Bring bằng các hàm modular eliptic [@hermite1858]. Đa thức bậc ba $x^3 - 3x - 2\cos 3\theta$ có các nghiệm $2\cos\theta$, $2\cos(\theta + 2\pi/3)$ và $2\cos(\theta + 4\pi/3)$. Vậy một hàm lượng giác giải phương trình bậc ba trong trường hợp có ba nghiệm thực. Hermite tìm ra điều tương tự cho phương trình bậc năm, ở một tầng cao hơn. Một hàm modular và phép biến đổi bậc 5 của nó thỏa một phương trình bậc 6, gọi là phương trình modular. Hermite khớp một giải thức của nó với dạng Bring. Kronecker tìm ra một con đường khác trong cùng năm đó, và Brioschi tìm ra con đường thứ ba.

Klein giải thích các lời giải này bằng hình học trong các bài giảng của ông về khối hai mươi mặt [@klein1884]. Các phép quay của khối hai mươi mặt đều lập thành một nhóm đẳng cấu với $A_5$ (@exr:alt-icosahedron-a5). Nhóm có 60 phần tử: phần tử đơn vị, 24 phép quay quanh 6 trục đi qua các đỉnh đối diện, 20 phép quay quanh 10 trục đi qua các mặt đối diện, và 15 phép quay quanh 15 trục đi qua các cạnh đối diện (@fig:quin-icosahedron). Các số đếm này là cỡ của các lớp $1, 12, 12, 20, 15$ của $A_5$. Klein chiếu khối hai mươi mặt lên mặt cầu Riemann. Hàm nhận cùng một giá trị trên mỗi quỹ đạo của 60 phép quay là một hàm hữu tỉ bậc 60. Giải phương trình khối hai mươi mặt, tức là nghịch đảo của hàm đó, sẽ giải được mọi đa thức bậc năm, một khi đã ghép thêm một số căn bậc hai, trong đó có căn bậc hai của biệt thức.

::: figure fig:quin-icosahedron {fig=a5-quin-icosahedron width=0.6}
Khối hai mươi mặt đều với một trục của mỗi loại. Qua các đỉnh đối diện: cấp 5. Qua tâm của các mặt đối diện: cấp 3. Qua trung điểm của các cạnh đối diện: cấp 2. 60 phép quay lập thành một nhóm đẳng cấu với $A_5$.
:::

Vậy phương trình bậc năm giải được bằng một hàm nghịch đảo một hàm hữu tỉ bậc 60, dù không giải được bằng căn thức. Bài toán thứ mười ba của Hilbert, nêu ra năm 1900, hỏi các hàm như vậy cần bao nhiêu biến với bậc 7. Năm 1957, Kolmogorov và Arnold chứng minh rằng các hàm liên tục hai biến là đủ, nên câu hỏi đòi hỏi các hàm đại số hoặc giải tích. Ở dạng đó, nó vẫn còn mở.

## Giải bằng số

Máy tính tìm các nghiệm của một đa thức bậc năm với độ chính xác tùy ý mà không cần công thức. Phép đếm Sturm của @alg:quin-sturm cô lập mỗi nghiệm thực trong một khoảng các số hữu tỉ, và phương pháp chia đôi hoặc phương pháp Newton thu hẹp khoảng đó. Với các nghiệm phức, người ta dùng phương pháp Durand-Kerner, hoặc các trị riêng của ma trận đồng hành. Nhóm Galois không giới hạn phương pháp nào trong số này. Định lý Abel-Ruffini là một định lý về một loại công thức, không phải về các nghiệm.

::: check chk:quin-beyond
1. Cho $\alpha$ là một nghiệm của $x^5 - 4x + 2$, và $\beta = \alpha + 1$. Đa thức tối tiểu của $\beta$ là gì, và vì sao nhóm của nó là $S_5$?
2. Tìm $\lambda$ biến $y^5 + 16y + 32$ thành dạng Bring bằng $y = \lambda z$, và cho biết đa thức bậc năm thu được.
3. Kiểm tra rằng $1 + 24 + 20 + 15 = 60$ và ghép bốn số đó với các trục của @fig:quin-icosahedron.
:::
