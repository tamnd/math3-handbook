---
title: Môđun xạ ảnh
source: content/A6-modules/03-projective-modules/02-proj-lifting.md
source_hash: "c3cdea63"
translator: agent
reviewed_by: ""
---

## Tính chất nâng

::: definition def:proj-projective (Môđun xạ ảnh)
Một $R$-môđun trái $P$ là một **môđun xạ ảnh** khi với mọi đồng cấu toàn ánh $p: M \to N$ của các $R$-môđun trái và mọi đồng cấu $f: P \to N$, có một đồng cấu $g: P \to M$ với $pg = f$.
:::

::: lean def:proj-projective
:::

Theo @lem:proj-free-lift, mọi môđun tự do đều xạ ảnh. Nói chung ánh xạ nâng không duy nhất, và định nghĩa chỉ đòi hỏi một ánh xạ nâng. Để chỉ ra một môđun không xạ ảnh, ta cần một toàn ánh và một ánh xạ không có ánh xạ nâng. Môđun $\mathbb{Z}/2$ trên $\mathbb{Z}$ là một môđun như vậy (@fig:proj-opening): một ánh xạ nâng của ánh xạ đồng nhất của $\mathbb{Z}/2$ qua $\mathbb{Z} \to \mathbb{Z}/2$ sẽ là một đồng cấu $g: \mathbb{Z}/2 \to \mathbb{Z}$ với $g(1) \neq 0$, nhưng $2g(1) = g(0) = 0$ buộc $g(1) = 0$.

## Bốn dạng của một định nghĩa

::: theorem thm:proj-equivalent (Bốn dạng của tính xạ ảnh)
Với một $R$-môđun trái $P$, các điều sau là tương đương.

1. $P$ là xạ ảnh.
2. Mọi dãy khớp ngắn $0 \to K \to M \xrightarrow{p} P \to 0$ đều chẻ ra.
3. $P$ là một hạng tử trực tiếp của một môđun tự do: có một môđun tự do $F$ và một môđun $Q$ với $F \cong P \oplus Q$.
4. Có một môđun tự do $F$ và một lũy đẳng $e \in \operatorname{End}_R(F)$ với $P \cong eF$.

Nếu $P$ được sinh bởi $n$ phần tử thì có thể lấy $F$ trong 3 và 4 là $R^n$.
:::

::: proof
1 suy ra 2. Ta nâng ánh xạ đồng nhất của $P$ qua $p$. Ta được $s: P \to M$ với $ps = \mathrm{id}_P$, nên dãy chẻ ra (@thm:modh-split, định lý này đúng trên mọi vành theo Chương 2).

2 suy ra 3. Chọn một toàn ánh $p: F \to P$ từ một môđun tự do, với $F = R^n$ nếu $P$ được sinh bởi $n$ phần tử. Dãy $0 \to \ker p \to F \to P \to 0$ chẻ ra theo 2, nên $F \cong P \oplus \ker p$.

3 suy ra 1. Cho $i: P \to F$ và $\pi: F \to P$ là phép nhúng và phép chiếu của tổng, nên $\pi i = \mathrm{id}_P$. Cho $p: M \to N$ là toàn ánh và $f: P \to N$. Ánh xạ $f\pi: F \to N$ nâng được thành $h: F \to M$ với $ph = f\pi$, theo @lem:proj-free-lift. Khi đó $g = hi$ thỏa $pg = phi = f\pi i = f$.

3 và 4 tương đương theo @thm:lmod-summands-idempotents. Một phân tích $F = P \oplus Q$ cho phép chiếu $e$ lên $P$ dọc theo $Q$, một lũy đẳng với $eF = P$. Một lũy đẳng $e$ cho $F = eF \oplus (1 - e)F$.
:::

::: lean thm:proj-equivalent
:::

Mỗi dạng có công dụng riêng. Dạng thứ nhất là định nghĩa, và là dạng cần kiểm tra khi có sẵn một ánh xạ. Dạng thứ hai nói rằng một toàn ánh lên một môđun xạ ảnh luôn có một lát cắt. Dạng thứ ba cho các ví dụ, và dạng thứ tư biến một môđun xạ ảnh hữu hạn sinh thành một ma trận vuông $e$ với $e^2 = e$, thứ mà @sec:proj-idempotents dùng để tính toán.

Dạng thứ hai cũng giải thích phần cuối của @sec:proj-free. Dãy $0 \to 2\mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2 \to 0$ không chẻ ra, nên $\mathbb{Z}/2$ không xạ ảnh trên $\mathbb{Z}$. Dãy $0 \to Se_{22} \to S \to k^2 \to 0$ trên $S = M_2(k)$ chẻ ra, và trong @sec:proj-examples, môđun cột $k^2$ hóa ra là xạ ảnh.

::: pitfall pit:proj-sub-quotient (Môđun con và môđun thương)
Một môđun con hay một môđun thương của một môđun xạ ảnh không nhất thiết là xạ ảnh. Vành $\mathbb{Z}/4$ là tự do trên chính nó, và môđun con $2\mathbb{Z}/4\mathbb{Z} \cong \mathbb{Z}/2$ của nó không xạ ảnh trên $\mathbb{Z}/4$ (@exr:proj-z2-z4). Mọi môđun đều là thương của một môđun tự do, nên thương có thể là bất cứ môđun nào. Chỉ có các hạng tử trực tiếp là an toàn, theo dạng 3.
:::

## Tổng của các môđun xạ ảnh

::: proposition prop:proj-direct-sum (Tổng trực tiếp)
Một tổng trực tiếp $P = \bigoplus_{i \in I} P_i$ của các $R$-môđun trái là xạ ảnh khi và chỉ khi mỗi $P_i$ là xạ ảnh.
:::

::: proof
Giả sử mỗi $P_i$ là xạ ảnh. Cho $p: M \to N$ là toàn ánh và $f: P \to N$. Với mỗi $i$, thu hẹp $f_i$ của $f$ lên $P_i$ nâng được thành $g_i: P_i \to M$ với $pg_i = f_i$. Một đồng cấu đi ra từ một tổng trực tiếp được cho bởi một họ bất kỳ các đồng cấu đi ra từ các hạng tử, nên có $g: P \to M$ có thu hẹp lên mỗi $P_i$ là $g_i$. Khi đó $pg$ và $f$ trùng nhau trên mỗi $P_i$, nên $pg = f$.

Ngược lại, giả sử $P$ là xạ ảnh, và cố định $j$. Theo dạng 3, $P \oplus Q = F$ với $F$ tự do. Khi đó $P_j \oplus \bigl(\bigoplus_{i \neq j} P_i \oplus Q\bigr) = F$, nên $P_j$ là một hạng tử trực tiếp của $F$, và nó xạ ảnh theo dạng 3.
:::

::: lean prop:proj-direct-sum
:::

Nói riêng, một hạng tử trực tiếp của một môđun xạ ảnh là xạ ảnh, và $P \oplus Q$ là xạ ảnh khi $P$ và $Q$ là xạ ảnh. Tập chỉ số $I$ có thể vô hạn. Một môđun xạ ảnh không hữu hạn sinh là một hạng tử của một môđun tự do có hạng vô hạn.

::: check chk:proj-lifting
1. Dùng dạng 2 của @thm:proj-equivalent để chứng tỏ rằng $\mathbb{Z}/3$ không xạ ảnh trên $\mathbb{Z}$.
2. Cho $P$ và $Q$ là các môđun với $P \oplus Q$ tự do. Chứng tỏ rằng $Q$ là xạ ảnh.
3. Trên một trường $k$, vì sao mọi $k$-môđun đều xạ ảnh?
:::
