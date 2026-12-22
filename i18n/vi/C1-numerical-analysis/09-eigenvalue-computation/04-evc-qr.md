---
title: Thuật toán QR
source: content/C1-numerical-analysis/09-eigenvalue-computation/04-evc-qr.md
source_hash: "5592b750"
translator: agent
reviewed_by: ""
---

Các phương pháp cho đến giờ tìm từng trị riêng một. Để tìm tất cả, ta lặp trên cả một cơ sở cùng lúc, và giữ cơ sở trực chuẩn để các cột không cùng quay về phía $v_1$. Ý tưởng này, khi được tổ chức tốt, chính là thuật toán QR của @alg:nla-qr. Mục này chỉ ra vì sao nó hoạt động và vì sao các phép dịch làm nó nhanh.

## Phép lặp đồng thời

::: definition def:evc-simultaneous (Phép lặp đồng thời)
Cho $A$ là ma trận $n \times n$ và cho $\hat Q_0$ là ma trận $n \times p$ có các cột trực chuẩn. **Phép lặp đồng thời** tính, với $k = 1, 2, \dots$,
$$ Z_k = A \hat Q_{k - 1} , \qquad Z_k = \hat Q_k \hat R_k , $$
trong đó $\hat Q_k \hat R_k$ là phân tích QR của $Z_k$ với đường chéo dương trong $\hat R_k$.
:::

::: lean def:evc-simultaneous
:::

Cột đầu tiên của $\hat Q_k$ chạy phương pháp lũy thừa. Bao tuyến tính của $i$ cột đầu tiên là ảnh qua $A^k$ của bao tuyến tính của $i$ cột đầu tiên của $\hat Q_0$, và phân tích QR chỉ chọn một cơ sở trực chuẩn của nó. Khi $\lvert \lambda_i \rvert > \lvert \lambda_{i + 1} \rvert$, bao tuyến tính này tiến đến không gian con bất biến của $v_1, \dots, v_i$, với tốc độ $\lvert \lambda_{i + 1} / \lambda_i \rvert$ [@golubvanloan2013, Section 7.3]. Vậy cột $i$ của $\hat Q_k$, vốn trực giao với $i - 1$ cột đầu tiên, tiến đến hướng trong không gian con đó trực giao với $v_1, \dots, v_{i - 1}$.

Ví dụ: Với một $A$ đối xứng thực, các hướng này chính là các vectơ riêng $v_1, \dots, v_n$, và $\hat Q_k^{\mathsf T} A \hat Q_k$ tiến đến ma trận đường chéo của các trị riêng.

Phản ví dụ: Nếu $A$ là một phép quay mặt phẳng một góc $90°$, thì $\lvert \lambda_1 \rvert = \lvert \lambda_2 \rvert = 1$, và cột đầu tiên của $\hat Q_k$ quay $90°$ ở mỗi bước mà không hội tụ.

## Thuật toán QR là phép lặp đồng thời

Thuật toán QR không dịch đặt $A_0 = A$ và, với $k \ge 1$, phân tích $A_{k - 1} = Q_k R_k$ rồi nhân các nhân tử theo thứ tự ngược lại:

```go file=examples/C1/eigen/eigen.go region=qr-unshifted
q, r := QR(a)       // A_k = Q_{k+1} R_{k+1}
a = Mul(r, q)       // A_{k+1} = R_{k+1} Q_{k+1} = Q_{k+1}^T A_k Q_{k+1}
Qbar = Mul(Qbar, q) // the product Q_1 ... Q_{k+1}
```

::: theorem thm:evc-qr-simultaneous (QR và phép lặp đồng thời)
Cho $A$ khả nghịch, lấy các phân tích QR với đường chéo dương trong $R_k$, và đặt $\bar Q_k = Q_1 Q_2 \cdots Q_k$ và $\bar R_k = R_k \cdots R_2 R_1$. Khi đó
$$ A^{k} = \bar Q_k \bar R_k , \qquad A_k = \bar Q_k^{\mathsf T} A \bar Q_k . $$ {#eq:evc-qr-power}
Do đó $\bar Q_k$ bằng ma trận $\hat Q_k$ của phép lặp đồng thời với $p = n$ và $\hat Q_0 = I$.
:::

::: proof
Vì $R_k = Q_k^{\mathsf T} A_{k - 1}$, ta có $A_k = R_k Q_k = Q_k^{\mathsf T} A_{k - 1} Q_k$, và quy nạp cho $A_k = \bar Q_k^{\mathsf T} A \bar Q_k$. Với các lũy thừa, trường hợp $k = 1$ là $A = Q_1 R_1$. Nếu $A^{k - 1} = \bar Q_{k - 1} \bar R_{k - 1}$, thì
$$ A^{k} = A \bar Q_{k - 1} \bar R_{k - 1} = \bar Q_{k - 1} A_{k - 1} \bar R_{k - 1} = \bar Q_{k - 1} Q_k R_k \bar R_{k - 1} = \bar Q_k \bar R_k , $$
trong đó bước thứ hai dùng $A \bar Q_{k - 1} = \bar Q_{k - 1} A_{k - 1}$. Với khẳng định cuối, giả sử $\hat Q_{k - 1} = \bar Q_{k - 1}$. Khi đó $Z_k = A \bar Q_{k - 1} = \bar Q_{k - 1} A_{k - 1} = \bar Q_k R_k$, một phân tích QR với đường chéo dương. Vì $Z_k$ khả nghịch, phân tích này duy nhất, nên $\hat Q_k = \bar Q_k$.
:::

::: lean thm:evc-qr-simultaneous
:::

Vậy phần tử $(i, j)$ của $A_k$ là $q_i^{\mathsf T} A q_j$ với các cột $q_i$ của $\bar Q_k$. Với một $A$ đối xứng có $\lvert \lambda_1 \rvert > \dots > \lvert \lambda_n \rvert$, các phần tử ngoài đường chéo tiến đến 0 và phần tử dưới đường chéo $(j + 1, j)$ giảm theo hệ số khoảng $\lvert \lambda_{j + 1} / \lambda_j \rvert$ mỗi bước [@trefethenbau1997, Lecture 28]. Thuật toán QR làm việc này mà không tính tường minh $A^k$, và các nhân tử trực giao giữ cho nó ổn định ngược. A2 đưa $A$ về dạng Hessenberg trước (@thm:nla-hessenberg), vì một bước QR giữ nguyên dạng đó và khi đó tốn $O(n^{2})$ flop (@thm:nla-qr-step); một ma trận đối xứng trở thành ba đường chéo, và một bước tốn $O(n)$.

@fig:evc-qr (a) chạy 40 bước không dịch trên ma trận ba đường chéo $B$ của @fig:evc-rqi. Bốn phần tử dưới đường chéo giảm theo các tỉ số $0.73$, $0.71$, $0.60$ và $0.14$. Chỉ phần tử cuối cùng hội tụ trong một thời gian có ích.

## Phép hạ bậc và các phép dịch

Khi phần tử $h_{n, n - 1}$ nhỏ hơn đơn vị làm tròn nhân với $\lvert h_{n - 1, n - 1} \rvert + \lvert h_{nn} \rvert$, ta đặt nó bằng 0. Khi đó ma trận là tam giác khối, $h_{nn}$ là một trị riêng của một ma trận cách $H$ một lượng cỡ đó, và phép lặp tiếp tục trên khối đầu $(n - 1) \times (n - 1)$. Bước này là **phép hạ bậc**. Nếu một phần tử dưới đường chéo khác trở nên không đáng kể, bài toán tách thành hai bài toán nhỏ hơn theo cùng cách.

Hàng cuối cùng hội tụ nhanh nhất, và một phép dịch làm nó còn nhanh hơn. Một bước với phép dịch $s$ phân tích $A_{k - 1} - sI = Q_k R_k$ và đặt $A_k = R_k Q_k + sI$. Theo @thm:evc-qr-simultaneous áp dụng cho $A - sI$, cột cuối cùng của $\bar Q_k$ chạy phép lặp nghịch đảo với phép dịch $s$ (@exr:nla-qr-power), nên $h_{n, n - 1}$ giảm theo hệ số $\lvert \lambda_n - s \rvert / \lvert \lambda_{n - 1} - s \rvert$ của @prop:evc-inverse-rate. Với $s = h_{nn}$, tức thương Rayleigh của cột cuối cùng, đây là phép lặp thương Rayleigh, và với một ma trận đối xứng sự hội tụ là bậc ba. Có một trường hợp làm nó thất bại.

::: example ex:evc-qr-stall
Lấy $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, với các trị riêng $1$ và $-1$. Phép dịch Rayleigh là $h_{22} = 0$. Phân tích QR là $A = A \cdot I$, nên $RQ = A$, và phép lặp không di chuyển. Vectơ $e_2$ có thương Rayleigh 0, nằm chính giữa hai trị riêng, và phép lặp nghịch đảo từ nó không chọn được bên nào.
:::

::: definition def:evc-wilkinson-shift (Phép dịch Wilkinson)
Cho khối $2 \times 2$ cuối của $H$ là $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$. **Phép dịch Wilkinson** là trị riêng của khối này gần $d$ hơn. Với một khối đối xứng ($c = b$), nó là
$$ s = d - \frac{\operatorname{sign}(\delta) \, b^{2}}{\lvert \delta \rvert + \sqrt{\delta^{2} + b^{2}}} , \qquad \delta = \frac{a - d}{2} , $$ {#eq:evc-wilkinson-shift}
với $\operatorname{sign}(0) = 1$.
:::

::: lean def:evc-wilkinson-shift
:::

Trong @ex:evc-qr-stall, khối là toàn bộ ma trận, và phép dịch Wilkinson là một trị riêng chính xác, nên một bước là hạ bậc được. Nói chung, phép dịch này tốt như phép dịch Rayleigh khi gần hội tụ, vì khi đó $b$ nhỏ và $s - d = O(b^{2})$. Khi xa hội tụ, nó dùng nhiều thông tin của ma trận hơn. Wilkinson chứng minh rằng với một ma trận ba đường chéo đối xứng, thuật toán QR với phép dịch này luôn hội tụ [@wilkinson1968], và trong thực hành nó cần hai hoặc ba bước cho mỗi trị riêng. Vòng lặp có dịch của `Eig`, cùng với phép kiểm tra hạ bậc, là:

```go file=examples/C1/eigen/eigen.go region=qr-shifted
if cmplx.Abs(h[n-1][n-2]) <= eps*(cmplx.Abs(h[n-1][n-1])+cmplx.Abs(h[n-2][n-2])) {
    eig = append(eig, h[n-1][n-1]) // deflation: h_nn is an eigenvalue
    n, since = n-1, 0
    continue
}
s := Wilkinson(h[n-2][n-2], h[n-2][n-1], h[n-1][n-2], h[n-1][n-1])
if since > 0 && since%10 == 0 { // an exceptional shift breaks a rare cycle
    s = h[n-1][n-1] + complex(0.75*cmplx.Abs(h[n-1][n-2]), 0.5*cmplx.Abs(h[n-1][n-2]))
}
qrStep(h, n, s) // the leading n by n block becomes RQ + sI
steps, since = steps+1, since+1
```

@fig:evc-qr (b) chạy nó trên $B$. Mỗi phần tử dưới đường chéo chờ đến khi nó trở thành phần tử cuối cùng của khối đang hoạt động, rồi giảm xuống dưới $10^{-12}$ trong hai hoặc ba bước. Toàn bộ lần chạy cần 9 bước cho năm trị riêng.

::: figure fig:evc-qr {fig=c1-evc-qr width=0.95}
Các phần tử dưới đường chéo $\lvert h_{j + 1, j} \rvert$ của các ma trận lặp QR với ma trận ba đường chéo $B$. (a) Không có phép dịch, mỗi phần tử giảm với tốc độ $\lambda_{j + 1} / \lambda_j$; đường màu nhấn là $j = 4$, với tốc độ $0.14$. (b) Với phép dịch Wilkinson và phép hạ bậc, cả năm trị riêng được tìm thấy trong 9 bước.
:::

Một ma trận thực không đối xứng có thể có các trị riêng phức, và khi đó phép dịch Wilkinson là số phức. `Eig` làm việc trong số học phức. Thay vào đó, Francis gộp hai bước với các phép dịch $s$ và $\bar s$ thành một bước trong số học thực, và áp dụng nó một cách ẩn lên ma trận Hessenberg [@francis1962]. Phép dịch kép này là nền tảng của phương pháp trong LAPACK (@exr:nla-francis). Với nó, mọi trị riêng của một ma trận đầy $n \times n$ tốn khoảng $10 n^{3}$ flop, và các vectơ riêng tốn thêm khoảng $15 n^{3}$ [@golubvanloan2013, Section 7.5].

::: pitfall pit:evc-no-hessenberg
Đừng chạy các bước QR trên một ma trận đầy. Khi đó mỗi bước tốn $O(n^{3})$ flop, so với $O(n^{2})$ trên dạng Hessenberg, và phép đưa về dạng đó tốn khoảng bằng một hoặc hai bước như vậy.
:::

::: check chk:evc-qr
1. Chứng minh rằng $A_k = Q_k^{\mathsf T} A_{k - 1} Q_k$ với một bước QR không dịch.
2. Các trị riêng của một $A$ đối xứng là $8, 4, 2, 1$. Không có phép dịch, mỗi phần tử dưới đường chéo giảm với tốc độ nào?
3. Tính phép dịch Wilkinson của khối $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$.
:::
