---
title: Tiêu chuẩn Baer
source: content/A6-modules/07-injective-flat/02-injf-baer.md
source_hash: "1073466f"
translator: agent
reviewed_by: ""
---

## Mở rộng từ các iđêan

Vành $\mathbb{Z}/4$ có là một môđun nội xạ trên chính nó không? Định nghĩa đòi hỏi xét mọi ánh xạ đơn ánh $A \to B$, và ta không thể kiểm tra hết chúng. Baer đã chỉ ra rằng chỉ cần lấy $B = R$ và $A$ là một iđêan. Các iđêan của $\mathbb{Z}/4$ là $0$, $(2) = \{0, 2\}$ và $\mathbb{Z}/4$. Một ánh xạ tuyến tính $f: (2) \to \mathbb{Z}/4$ được xác định bởi $y = f(2)$, và $2y = f(4) = f(0) = 0$, nên $y = 0$ hoặc $y = 2$. Nếu $y = 0$, thì $f$ là thu hẹp của $0$. Nếu $y = 2$, thì $f$ là thu hẹp của ánh xạ đồng nhất. Vậy mỗi ánh xạ đi ra từ một iđêan đều mở rộng được lên $\mathbb{Z}/4$, và định lý dưới đây cho thấy $\mathbb{Z}/4$ là nội xạ.

$\mathbb{Z}/4$-môđun $\mathbb{Z}/2$ không qua được phép thử này. Ánh xạ $f: (2) \to \mathbb{Z}/2$ với $f(2) = 1$ là tuyến tính, vì $r \cdot 2 = 0$ trong $\mathbb{Z}/4$ chỉ khi $r$ chẵn. Một phần mở rộng $g$ sẽ có $g(2) = 2g(1) = 0 \neq 1$.

::: theorem thm:injf-baer (Tiêu chuẩn Baer)
Cho $R$ là một vành và $E$ là một $R$-môđun trái. Khi đó $E$ là nội xạ đúng khi, với mỗi iđêan trái $I$ của $R$, mỗi ánh xạ $R$-tuyến tính $f: I \to E$ mở rộng được thành một ánh xạ $R$-tuyến tính $R \to E$. Một cách tương đương, với mỗi $f$ như vậy có $e \in E$ với $f(a) = ae$ với mọi $a \in I$.
:::

::: lean thm:injf-baer
:::

Hai dạng của điều kiện là trùng nhau, vì một ánh xạ $R$-tuyến tính $g: R \to E$ có dạng $r \mapsto r\,g(1)$. Vậy $g$ mở rộng $f$ đúng khi $e = g(1)$ thỏa $f(a) = ae$ trên $I$.

::: proof
Điều kiện là trường hợp $A = I$, $B = R$ của định nghĩa, nên mỗi môđun nội xạ đều thỏa nó. Ngược lại, giả sử điều kiện được thỏa. Cho $i: A \to B$ là đơn ánh và $f: A \to E$. Ta thay $A$ bởi $i(A)$, sao cho $A \subseteq B$ và $i$ là phép bao hàm.

Một phần mở rộng bộ phận là một cặp $(C, h)$ gồm một môđun con $C$ với $A \subseteq C \subseteq B$ và một ánh xạ tuyến tính $h: C \to E$ trùng với $f$ trên $A$. Đặt $(C, h) \leq (C', h')$ khi $C \subseteq C'$ và $h'$ trùng với $h$ trên $C$. Cặp $(A, f)$ là một phần mở rộng bộ phận. Cho $(C_k, h_k)$ là một xích các phần mở rộng bộ phận. Hợp $C$ của các $C_k$ là một môđun con, vì hai phần tử bất kỳ của $C$ nằm trong cùng một $C_k$. Đặt $h(c) = h_k(c)$ với $c \in C_k$. Giá trị này không phụ thuộc vào $k$, vì các $h_k$ trùng nhau ở nơi chúng chồng lên nhau. Vậy $(C, h)$ là một cận trên của xích. Theo bổ đề Zorn (@thm:fld-zorn), có một phần mở rộng bộ phận tối đại $(C, h)$.

Giả sử $C \neq B$, và chọn $b \in B$ với $b \notin C$. Tập $I = \{r \in R : rb \in C\}$ là một iđêan trái, và $\varphi(r) = h(rb)$ là một ánh xạ tuyến tính $I \to E$. Theo điều kiện, có $e \in E$ với $h(rb) = re$ với mọi $r \in I$. Đặt $C' = C + Rb$ và $h'(c + rb) = h(c) + re$. Ánh xạ này xác định tốt: nếu $c + rb = c' + r'b$, thì $(r - r')b = c' - c \in C$, nên $r - r' \in I$ và $h(c') - h(c) = h((r - r')b) = (r - r')e$. Ánh xạ $h'$ tuyến tính và trùng với $h$ trên $C$, nên $(C', h')$ là một phần mở rộng bộ phận lớn hơn $(C, h)$. Điều này không thể xảy ra, nên $C = B$, và $g = h$ mở rộng $f$.
:::

@fig:injf-zorn minh họa phép chứng minh. Bổ đề Zorn không cho một phương pháp nào để tìm $g$. Với $B$ hữu hạn sinh, bước đi từ $C$ đến $C + Rb$, áp dụng một lần cho mỗi phần tử sinh, cho $g$ sau hữu hạn bước.

::: figure fig:injf-zorn {fig=a6-injf-zorn width=0.9}
Phép chứng minh tiêu chuẩn Baer. Các phần mở rộng bộ phận $(C, h)$ của $f: A \to E$ lớn dần bên trong $B$, và hợp của một xích các phần mở rộng như vậy là một phần mở rộng bộ phận. Tại một $(C, h)$ tối đại, một phần tử $b \notin C$ cho iđêan $I = \{r : rb \in C\}$. Một phần tử $e$ với $h(rb) = re$ trên $I$ mở rộng $h$ lên $C + Rb$ bởi $h(c + rb) = h(c) + re$.
:::

## Môđun chia được

Trên $\mathbb{Z}$, điều kiện của Baer rất dễ đọc. Một iđêan khác không có dạng $n\mathbb{Z}$ với $n \geq 1$, và một ánh xạ $f: n\mathbb{Z} \to E$ được xác định bởi $d = f(n)$, có thể là một phần tử bất kỳ của $E$. Nó mở rộng được khi có một $e$ thỏa $ne = d$. Vậy $E$ là nội xạ khi mỗi phần tử của $E$ chia được cho mỗi $n \geq 1$.

::: definition def:injf-divisible (Môđun chia được)
Cho $R$ là một miền nguyên. Một $R$-môđun $D$ là một **môđun chia được** nếu với mỗi $d \in D$ và mỗi $r \in R$ khác không, có $x \in D$ với $rx = d$, tức là nếu $rD = D$ với mỗi $r \neq 0$. Một $\mathbb{Z}$-môđun chia được là một nhóm chia được.
:::

::: lean def:injf-divisible
:::

::: theorem thm:injf-pid-divisible (Nội xạ nghĩa là chia được)
Cho $R$ là một miền nguyên và $E$ là một $R$-môđun.

1. Nếu $E$ là nội xạ, thì $E$ là chia được.
2. Nếu $R$ là một miền iđêan chính và $E$ là chia được, thì $E$ là nội xạ.
:::

::: proof
1. Cho $d \in E$ và $r \neq 0$. Vì $R$ là một miền nguyên, $sr = 0$ chỉ khi $s = 0$, nên $f: Rr \to E$, $f(sr) = sd$, là một ánh xạ tuyến tính xác định tốt. Theo @thm:injf-baer, có $e$ với $f(a) = ae$ trên $Rr$. Tại $a = r$, điều này cho $re = d$.

2. Cho $I$ là một iđêan và $f: I \to E$ tuyến tính. Khi đó $I = (a)$ với một $a$ nào đó. Nếu $a = 0$, ánh xạ $0$ mở rộng $f$. Nếu $a \neq 0$, chọn $e$ với $ae = f(a)$. Khi đó $f(sa) = s f(a) = (sa)e$ với mỗi $sa \in I$. Theo @thm:injf-baer, $E$ là nội xạ.
:::

::: lean thm:injf-pid-divisible
:::

::: example ex:injf-divisible-groups (Các nhóm chia được)
1. $\mathbb{Q}$ là chia được, vì $d = n(d/n)$. Các nhóm $\mathbb{R}$, $\mathbb{C}$ và mỗi không gian vectơ trên $\mathbb{Q}$ cũng vậy.
2. $\mathbb{Q}/\mathbb{Z}$ là chia được: $a/b + \mathbb{Z} = n\bigl(a/(bn) + \mathbb{Z}\bigr)$. Vậy $\mathbb{Q}$ và $\mathbb{Q}/\mathbb{Z}$ là các $\mathbb{Z}$-môđun nội xạ.
3. $\mathbb{Z}$ không chia được, vì $1 \notin 2\mathbb{Z}$. Một nhóm hữu hạn $A \neq 0$ không chia được, vì phép nhân với $\lvert A \rvert$ bằng $0$ trên $A$.
4. Với một trường $k$, trường $k(x)$ các hàm hữu tỉ là một $k[x]$-môđun chia được, và do đó nó là nội xạ.
:::

Phần 2 của định lý cần nhiều hơn một miền nguyên. Chẳng hạn, trên $k[x, y]$ có những môđun chia được không nội xạ [@lam1999, Section 3].

::: check chk:injf-baer
1. Dùng @thm:injf-baer để chỉ ra rằng $\mathbb{Z}/9$ là một $\mathbb{Z}/9$-môđun nội xạ.
2. Trong các nhóm $\mathbb{Z} \oplus \mathbb{Q}$, $\mathbb{Q}/\mathbb{Z} \oplus \mathbb{Q}$ và $\mathbb{Z}[1/2]$, nhóm nào là $\mathbb{Z}$-môđun nội xạ?
3. Tìm $n \geq 1$ và $d \in \mathbb{Z}/6$ sao cho $nx = d$ không có nghiệm trong $\mathbb{Z}/6$.
:::
