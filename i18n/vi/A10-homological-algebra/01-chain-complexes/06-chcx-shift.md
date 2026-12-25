---
title: "Phép dịch chuyển và phép cắt cụt"
source: content/A10-homological-algebra/01-chain-complexes/06-chcx-shift.md
source_hash: "c3fdf333"
translator: agent
reviewed_by: ""
---

## Phép dịch chuyển

::: definition def:chcx-shift (Phép dịch chuyển phức)
Cho $C$ là một phức và $n \in \mathbb{Z}$. **Phép dịch chuyển phức** $C$ đi $n$ bước cho phức $C[n]$ với
$$ C[n]^i = C^{i+n}, \qquad d_{C[n]} = (-1)^n d_C . $$ {#eq:chcx-shift}
Với một cấu xạ $f\colon A \to B$, cấu xạ $f[n]\colon A[n] \to B[n]$ là $f^{i+n}$ ở bậc $i$, không có dấu.
:::

::: lean def:chcx-shift
:::

Vậy $C[1]$ là $C$ được chuyển một chỗ sang trái, với vi phân đối, như trong @fig:chcx-shift. Một vật $M$ ở bậc $0$ trở thành $M[n]$, với $M$ ở bậc $-n$. Dấu không làm thay đổi các hạt nhân và các ảnh, nên
$$ H^i(C[n]) = H^{i+n}(C), \qquad H^i(f[n]) = H^{i+n}(f) . $$
Phép dịch chuyển là một tự đẳng cấu của $\mathsf{Ch}(\mathcal{A})$ với $C[n][m] = C[n+m]$. Nếu $f - g = ds + sd$, thì $f[n] - g[n]$ là $d_{B[n]}s' + s'd_{A[n]}$ với $s' = (-1)^n s$. Vậy phép dịch chuyển cũng là một tự đẳng cấu của $\mathsf{K}(\mathcal{A})$.

::: figure fig:chcx-shift {fig=a10-chcx-shift width=0.95}
Một phức và phức dịch chuyển của nó. Số hạng $C^i$ đứng ở bậc $i - 1$ trong $C[1]$, và mọi vi phân đã đổi dấu.
:::

Nếu không có dấu, ta được một phức $C'$ đẳng cấu với $C[1]$, qua $(-1)^i$ ở bậc $i$. Dù vậy, có dấu vẫn là lựa chọn đúng. Quy tắc dấu của @sec:chcx-hom-tensor sinh ra nó. Và trong Chương 2, phức $A[1]$ là một thương của nón của một cấu xạ $A \to B$, với vi phân $-d_A$.

## Phép cắt cụt

Ta cắt một phức ở bậc $n$, và ta muốn giữ đối đồng điều của nó ở một phía. Vì thế số hạng ở chỗ cắt phải thay đổi.

::: definition def:chcx-truncation (Phép cắt cụt) {lean="none: Mathlib không có các phép cắt cụt của một phức"}
Cho $C$ là một phức trong một phạm trù abel và $n \in \mathbb{Z}$. **Phép cắt cụt phức** $C$ tại $n$ có hai dạng:
$$ \tau^{\le n} C\colon \ \cdots \to C^{n-2} \to C^{n-1} \to Z^n(C) \to 0 \to \cdots $$
$$ \tau^{\ge n} C\colon \ \cdots \to 0 \to C^n/B^n(C) \to C^{n+1} \to C^{n+2} \to \cdots $$
:::

Có các cấu xạ chính tắc $\tau^{\le n}C \to C \to \tau^{\ge n}C$. Cấu xạ thứ nhất là một đẳng cấu trên $H^i$ với $i \leq n$, và $H^i(\tau^{\le n}C) = 0$ với $i > n$. Cấu xạ thứ hai là một đẳng cấu trên $H^i$ với $i \geq n$, và $H^i(\tau^{\ge n}C) = 0$ với $i < n$. @fig:chcx-truncation cho thấy cả hai.

::: figure fig:chcx-truncation {fig=a10-chcx-truncation width=0.95}
Một phức và các phức cắt cụt của nó tại $n = 1$. Các chấm có màu đánh dấu các bậc mà ở đó đối đồng điều có thể khác không. Trong $\tau^{\le 1}C$ số hạng cuối là $Z^1$, và trong $\tau^{\ge 1}C$ số hạng đầu là $C^1/B^1$. Cả hai đều giữ $H^1$.
:::

::: proposition prop:chcx-truncation (Các phép cắt cụt và phức thương) {lean="none: phát biểu dùng các phép cắt cụt của một phức, mà Mathlib không có"}
Cho $C$ là một phức trong một phạm trù abel.

1. Dãy $0 \to \tau^{\le n}C \to C \to C/\tau^{\le n}C \to 0$ là khớp, và cấu xạ chính tắc $C/\tau^{\le n}C \to \tau^{\ge n+1}C$ là một tựa đẳng cấu.
2. Nếu $f$ và $g$ đồng luân với nhau, thì $\tau^{\le n}f$ và $\tau^{\le n}g$ cũng vậy, và $\tau^{\ge n}f$ và $\tau^{\ge n}g$ cũng vậy.
3. Nếu $H^i(C) = 0$ với mọi $i \neq n$, thì $H^n(C)[-n] \leftarrow \tau^{\le n}C \to C$ là các tựa đẳng cấu.
:::

::: proof
Với phần 1, phức thương $Q = C/\tau^{\le n}C$ là
$$ \cdots \to 0 \to C^n/Z^n(C) \to C^{n+1} \to C^{n+2} \to \cdots . $$
Vi phân đầu tiên của nó là đơn cấu, và ảnh của vi phân này là $B^{n+1}(C)$. Cấu xạ đến $\tau^{\ge n+1}C$ là ánh xạ thương $C^{n+1} \to C^{n+1}/B^{n+1}(C)$ ở bậc $n+1$ và là cấu xạ đồng nhất ở các bậc cao hơn. Vậy $H^n(Q) = 0$, và ở các bậc $i \geq n + 1$ cả hai phức có đối đồng điều $H^i(C)$.

Với phần 2, cho $f - g = ds + sd$. Ở các bậc $i \leq n$, các hạn chế của các $s^i$ có giá trị ở các bậc $i - 1 \leq n - 1$, nơi phức cắt cụt có số hạng đầy đủ. Vậy chúng lập thành một đồng luân của các cấu xạ đã cắt cụt. Khẳng định cho $\tau^{\ge n}$ là đối ngẫu.

Với phần 3, phép nhúng là một tựa đẳng cấu, vì đối đồng điều ở trên bậc $n$ là $0$. Cấu xạ kia là ánh xạ thương $Z^n(C) \to H^n(C)$ ở bậc $n$.
:::

Các *phép cắt cụt thô* cắt mà không giữ gìn gì: $\sigma^{\ge n}C$ có các số hạng $C^i$ với $i \geq n$ và $0$ với $i < n$, và $\sigma^{\le n}C$ có các số hạng $C^i$ với $i \leq n$. Có một dãy khớp $0 \to \sigma^{\ge n+1}C \to C \to \sigma^{\le n}C \to 0$. Chúng dùng được trong mọi phạm trù cộng tính, nhưng chúng tạo ra đối đồng điều ở chỗ cắt: $H^n(\sigma^{\ge n}C) = Z^n(C)$. Chúng cũng không tác động trên $\mathsf{K}(\mathcal{A})$. Phức $\mathbb{Z} \xrightarrow{1} \mathbb{Z}$ ở các bậc $0$ và $1$ là co rút được, còn $\sigma^{\ge 1}$ của nó là $\mathbb{Z}[-1]$, một phức không co rút được.

::: check chk:chcx-shift
1. Một phức xích được đọc theo $C^i = C_{-i}$. Số hạng nào của nó đứng ở bậc xích $n$ của $C[1]$?
2. Tính $\tau^{\le 0}$ và $\tau^{\ge 0}$ của phức $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ ở các bậc $0$ và $1$.
3. Tính $\tau^{\le n}$ của phức @eq:chcx-periodic. Đối đồng điều của nó ở bậc $n$ là gì?
:::
