---
title: Mở rộng môđun
source: content/A6-modules/02-exact-sequences/05-exsq-extensions.md
source_hash: "57b5baae"
translator: agent
reviewed_by: ""
---

## Các mở rộng tương đương

Cho hai môđun $A$ và $C$, ta tìm mọi môđun $E$ chứa một bản sao của $A$ với thương là $C$. A3 đã đặt cùng câu hỏi này cho nhóm. Với môđun, câu trả lời đều đặn hơn, và mục này giải nó cho trường hợp $A = C = \mathbb{Z}/p$.

::: definition def:exsq-module-extension (Mở rộng môđun)
Cho $A$ và $C$ là các $R$-môđun trái. Một **mở rộng môđun** của $C$ bởi $A$ là một dãy khớp ngắn $0 \to A \xrightarrow{f} E \xrightarrow{g} C \to 0$. Hai mở rộng $E$ và $E'$ của $C$ bởi $A$ là *tương đương* nếu có một đồng cấu $\varphi: E \to E'$ với $\varphi f = f'$ và $g' \varphi = g$, tức là biểu đồ
$$ \begin{array}{ccccccccc} 0 & \to & A & \xrightarrow{f} & E & \xrightarrow{g} & C & \to & 0 \\ & & \| & & \downarrow{\scriptstyle \varphi} & & \| & & \\ 0 & \to & A & \xrightarrow{f'} & E' & \xrightarrow{g'} & C & \to & 0 \end{array} $$ {#eq:exsq-equivalence}
giao hoán.
:::

::: lean def:exsq-module-extension
:::

Theo bổ đề năm ngắn (@prop:exsq-short-five), ánh xạ $\varphi$ là một đẳng cấu, và nghịch đảo của nó cũng là một ánh xạ như vậy. Vậy sự tương đương này là một quan hệ tương đương: nó phản xạ với $\varphi = \mathrm{id}$, đối xứng với $\varphi^{-1}$, và bắc cầu nhờ phép hợp thành. *Mở rộng chẻ ra* là $0 \to A \to A \oplus C \to C \to 0$, và theo @thm:modh-split, một mở rộng tương đương với nó khi và chỉ khi mở rộng đó chẻ ra.

Sự tương đương đòi hỏi nhiều hơn $E \cong E'$. Đẳng cấu phải là ánh xạ đồng nhất trên $A$ và trên $C$. Bây giờ ta sẽ thấy đây là một ràng buộc thực sự.

## Các mở rộng của ℤ/p bởi ℤ/p

::: proposition prop:exsq-zp-extensions (Các mở rộng của ℤ/p bởi ℤ/p) {lean="none: phép phân loại cần đếm mọi lớp tương đương của các mở rộng, một phép xét trường hợp dài mà Lean chưa có"}
Cho $p$ là một số nguyên tố. Có đúng $p$ lớp mở rộng của $\mathbb{Z}/p$ bởi $\mathbb{Z}/p$ như các $\mathbb{Z}$-môđun. Một lớp là lớp chẻ ra, với môđun ở giữa là $\mathbb{Z}/p \oplus \mathbb{Z}/p$. Cả $p - 1$ lớp còn lại đều có môđun ở giữa là $\mathbb{Z}/p^2$.
:::

::: proof
Cho $0 \to \mathbb{Z}/p \xrightarrow{f} E \xrightarrow{g} \mathbb{Z}/p \to 0$ là một mở rộng. Chọn $e \in E$ với $g(e) = 1$. Khi đó $g(pe) = p \cdot 1 = 0$, nên $pe \in \ker g = \operatorname{im} f$, và $pe = f(c)$ với đúng một $c \in \mathbb{Z}/p$, vì $f$ là đơn ánh.

*Số $c$ không phụ thuộc vào $e$.* Một lựa chọn khác có dạng $e + f(a)$ với $a \in \mathbb{Z}/p$, và $p(e + f(a)) = pe + f(pa) = pe$, vì $pa = 0$ trong $\mathbb{Z}/p$.

*Mọi phần tử của $E$ có dạng $f(a) + je$.* Với $x \in E$, gọi $j$ là một số nguyên với $g(x) = j \bmod p$. Khi đó $g(x - je) = 0$, nên $x - je = f(a)$ với một $a$ nào đó.

*Các mở rộng tương đương có cùng $c$.* Cho $\varphi: E \to E'$ là một phép tương đương. Khi đó $g'(\varphi(e)) = g(e) = 1$, nên $\varphi(e)$ là một phần tử nâng của $1$ trong $E'$, và $p\varphi(e) = \varphi(f(c)) = f'(c)$. Vậy $c' = c$.

*Các mở rộng có cùng $c$ thì tương đương.* Cho $e'$ là một phần tử nâng của $1$ trong $E'$ với $pe' = f'(c)$. Định nghĩa $\varphi(f(a) + je) = f'(a) + je'$. Để thấy ánh xạ này xác định tốt, giả sử $f(a) + je = f(b) + ke$. Áp dụng $g$, ta được $j \equiv k \pmod p$, chẳng hạn $k = j + tp$. Khi đó $f(a) = f(b) + tpe = f(b + tc)$, nên $a = b + tc$, và $f'(a) + je' = f'(b) + tf'(c) + je' = f'(b) + tpe' + je' = f'(b) + ke'$. Ánh xạ $\varphi$ cộng tính, và các đẳng thức $\varphi f = f'$ và $g'\varphi = g$ suy ra ngay từ công thức của nó.

*Mọi $c$ đều xuất hiện.* Với $c = 0$, lấy mở rộng chẻ ra, trong đó $e = (0, 1)$ có $pe = 0$. Với $c \neq 0$, lấy $E = \mathbb{Z}/p^2$, với $g(x) = x \bmod p$ và $f(a) = p c^{-1} a$, trong đó $c^{-1}$ là nghịch đảo của $c$ modulo $p$ và $c^{-1}a$ được xem như một số nguyên. Ánh xạ $f$ này xác định tốt và là đơn ánh, ảnh của nó là $p\mathbb{Z}/p^2 = \ker g$, và với $e = 1$ ta có $pe = p = f(c)$.

Vậy các lớp tương ứng với các phần tử $c$ của $\mathbb{Z}/p$. Khi $c \neq 0$, phần tử $f(c)$ có cấp $p$, nên $e$ có cấp $p^2$, và $E$ có cấp $p^2$. Do đó $E$ là môđun cyclic, $E \cong \mathbb{Z}/p^2$.
:::

@fig:exsq-extensions vẽ ba lớp với $p = 3$.

::: figure fig:exsq-extensions {fig=a6-exsq-extensions width=0.95}
Ba lớp mở rộng của $\mathbb{Z}/3$ bởi $\mathbb{Z}/3$. Bên trái: $\mathbb{Z}/3 \oplus \mathbb{Z}/3$, mở rộng chẻ ra. Ở giữa và bên phải: $\mathbb{Z}/9$ với $f(x) = 3x$, và với $g(1) = 1$ hoặc $g(1) = 2$; các chấm tô màu nằm trên $1$. Hai mở rộng sau có cùng môđun ở giữa, nhưng chúng không tương đương.
:::

::: example ex:exsq-same-middle (Cùng một môđun ở giữa, hai lớp)
Lấy $p = 3$ và $E = E' = \mathbb{Z}/9$ với $f(x) = f'(x) = 3x$. Đặt $g(x) = x \bmod 3$ và $g'(x) = 2x \bmod 3$. Cả hai hàng đều khớp. Trong $E$, phần tử nâng của $1$ là $e = 1$, và $3e = 3 = f(1)$, nên $c = 1$. Trong $E'$, phần tử nâng của $1$ là $e' = 2$, vì $g'(2) = 4 \bmod 3 = 1$, và $3e' = 6 = f'(2)$, nên $c' = 2$. Hai mở rộng này không tương đương, dù các môđun ở giữa của chúng bằng nhau. Một đẳng cấu $\varphi$ của $\mathbb{Z}/9$ với $\varphi f = f'$ phải giữ nguyên $3$, nên nó là phép nhân với một phần tử khả nghịch $u \equiv 1 \pmod 3$. Khi đó $g'\varphi(1) = 2u \bmod 3 = 2$, trong khi $g(1) = 1$.
:::

## Tổng Baer

Các lớp mở rộng của $C$ bởi $A$ tạo thành một nhóm abel. Baer định nghĩa tổng của hai mở rộng vào năm 1934 [@baer1934]. Ta lấy tích thớ của $E \oplus E' \to C \oplus C$ trên đường chéo của $C$, rồi lấy thương theo phản đường chéo của $A$. Phần tử không là lớp chẻ ra. Với $C = A = \mathbb{Z}/p$, tổng Baer cộng các bất biến: lớp của $c$ cộng lớp của $c'$ là lớp của $c + c'$. Vậy nhóm các lớp là $\mathbb{Z}/p$. A10 gọi nhóm này là $\operatorname{Ext}^1_R(C, A)$ và tính nó từ một giải thức xạ ảnh của $C$. Chương 3 trình bày bước đầu tiên của phương pháp đó.

::: check chk:exsq-extensions
1. Tìm bất biến $c$ của mở rộng $0 \to \mathbb{Z}/5 \xrightarrow{f} \mathbb{Z}/25 \xrightarrow{g} \mathbb{Z}/5 \to 0$ với $f(x) = 10x$ và $g(x) = x \bmod 5$.
2. Các mở rộng $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ có tương đương với nhau hết không? Có bao nhiêu lớp?
3. Vì sao dãy $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \oplus \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$, với $f(x) = (x, x)$ và $g(x, y) = x + y$, chẻ ra?
:::
