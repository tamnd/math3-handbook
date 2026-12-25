---
title: "Một tháp các trường"
source: content/A10-homological-algebra/10-grothendieck-spectral-sequence/08-grss-fields.md
source_hash: "bb018412"
translator: agent
reviewed_by: ""
---

## Các nhóm Brauer của một tháp {#sec:grss-link-fields link=A5}

Cho $k \subseteq L \subseteq M$ là các trường, và cho $M/k$ và $L/k$ là các mở rộng Galois hữu hạn. Đặt $G = \operatorname{Gal}(M/k)$ và $N = \operatorname{Gal}(M/L)$. Khi đó $N$ là chuẩn tắc trong $G$, và $Q = G/N$ là $\operatorname{Gal}(L/k)$. Nhóm $G$ tác động lên $A = M^\times$, và $A^N = L^\times$. Theo @thm:grco-hilbert-90, nhóm $H^1(N, M^\times)$ bằng $0$. Đây là hàng $q = 1$ của trang, nên ta ở trong tình huống của @cor:grss-inflation-restriction với $n = 2$. Nhắc lại rằng $\operatorname{Br}(L/k)$ là nhóm con của nhóm Brauer $\operatorname{Br}(k)$ gồm các lớp trở thành tầm thường trên $L$, và nó là $H^2(Q, L^\times)$ theo @thm:grco-brauer.

::: proposition prop:grss-brauer (Các nhóm Brauer trong một tháp) {lean="none: phát biểu dùng dãy phổ Lyndon Hochschild Serre, mà Mathlib không có"}
Có một dãy khớp
$$ 0 \to \operatorname{Br}(L/k) \to \operatorname{Br}(M/k) \to \operatorname{Br}(M/L)^Q \xrightarrow{\ d_3\ } H^3(Q, L^\times) \to H^3(G, M^\times) . $$ {#eq:grss-brauer}
Ánh xạ thứ nhất là phép nhúng, và ánh xạ thứ hai gửi lớp của $B$ đến lớp của $B \otimes_k L$. Một phần tử $x \in Q$ tác động lên $\operatorname{Br}(M/L)$ như sau: nó gửi lớp của $B$ đến lớp của cùng vành $B$, trong đó $a \in L$ bây giờ tác động như $x^{-1}(a)$ đã tác động.
:::

::: proof
Dãy khớp là @eq:grss-inflation-restriction với $n = 2$, với @thm:grco-brauer trong ba số hạng đầu của nó. Ánh xạ thứ nhất là ánh xạ nâng. Ở cuối Chương 6 ta đã thấy rằng tích chéo của một đối chu trình được nâng từ nhóm thương có lớp của tích chéo của đối chu trình đó, nên ánh xạ này là phép nhúng. Ánh xạ thứ hai là ánh xạ hạn chế, và @exr:grss-brauer-maps chỉ ra rằng nó là $[B] \mapsto [B \otimes_k L]$.
:::

Tính khớp tại hai vị trí đầu không có gì bất ngờ: một lớp trên $k$ trở thành tầm thường trên $L$, theo định nghĩa, là một lớp trong $\operatorname{Br}(L/k)$. Điều mới là vị trí thứ ba. Những lớp nào trên $L$ đến từ $k$? Chúng phải bất biến dưới $\operatorname{Gal}(L/k)$, và ánh xạ vượt $d_3$ là vật cản duy nhất cho chiều ngược lại.

::: example ex:grss-cyclic-tower (Một bước cyclic ở đáy)
Cho $Q = \operatorname{Gal}(L/k)$ là cyclic. Theo chu kỳ $2$ và Định lý 90 của Hilbert, $H^3(Q, L^\times) \cong H^1(Q, L^\times) = 0$. Vậy mọi lớp trong $\operatorname{Br}(M/L)^Q$ là lớp của $B \otimes_k L$ với một đại số đơn tâm $B$ nào đó trên $k$. Với $L = \mathbb{Q}(i)$ và $k = \mathbb{Q}$, điều này nói rằng: một lớp trên $\mathbb{Q}(i)$ mà một mở rộng Galois $M$ của $\mathbb{Q}$ phân rã đến từ $\mathbb{Q}$ đúng khi phép liên hợp phức cố định nó.
:::

::: check chk:grss-fields
1. Cho $k$ là một trường hữu hạn. @eq:grss-brauer nói gì, nếu bạn biết rằng $H^2(C_n, M^\times) = k^\times/N(M^\times) = 0$?
2. Cho các bậc $[M : L]$ và $[L : k]$ nguyên tố cùng nhau. Chỉ ra bằng @prop:grss-coprime rằng $d_3 = 0$ trong @eq:grss-brauer.
:::
