---
title: Ma trận ba đường chéo đối xứng, dãy Sturm và phương pháp Jacobi
source: content/C1-numerical-analysis/09-eigenvalue-computation/05-evc-sturm.md
source_hash: "829861b9"
translator: agent
reviewed_by: ""
---

Với một ma trận đối xứng thực, các trị riêng là thực và có điều kiện tốt (@cor:man-weyl), và công việc bắt đầu bằng một phép đưa về dạng đơn giản. Các phép phản xạ Householder của @thm:nla-hessenberg, áp dụng cho một $A$ đối xứng, cho một ma trận Hessenberg đối xứng, tức là một ma trận ba đường chéo. Khi tận dụng tính đối xứng, phép đưa về dạng này tốn khoảng $\frac{4}{3} n^{3}$ flop [@golubvanloan2013, Section 8.3]. Mục này đếm các trị riêng của ma trận ba đường chéo mà không tính chúng, rồi quay lại phương pháp cũ hơn của Jacobi, phương pháp này làm việc trên ma trận đầy.

## Số đếm Sturm

Cho $T$ là ma trận ba đường chéo đối xứng với đường chéo $a_1, \dots, a_n$ và đường chéo phụ $b_1, \dots, b_{n - 1}$, và cho $T_i$ là khối đầu $i \times i$ của nó.

::: definition def:evc-sturm (Dãy Sturm)
**Dãy Sturm** của $T$ tại điểm $x$ là $q_0(x), q_1(x), \dots, q_n(x)$, trong đó $q_i(x) = \det(T_i - xI)$. Nó thỏa mãn
$$ q_0 = 1 , \qquad q_1 = a_1 - x , \qquad q_i = (a_i - x) \, q_{i - 1} - b_{i - 1}^{2} \, q_{i - 2} \quad (i \ge 2) . $$ {#eq:evc-sturm}
[Số đếm Sturm]{.idx} $\nu(x)$ là số lần đổi dấu trong dãy.
:::

::: lean def:evc-sturm
:::

Hệ thức truy hồi đến từ việc khai triển $\det(T_i - xI)$ theo hàng cuối của nó. Nó có cùng dạng với hệ thức truy hồi ba số hạng của các đa thức trực giao (@eq:bap-three-term), và đây không phải là ngẫu nhiên, như Mục 6 chỉ ra. Trong dấu phẩy động, ta không tính các $q_i$, vì chúng bị tràn số. Ta tính các tỉ số $d_i = q_i / q_{i - 1}$, chúng là các phần tử trụ của phép khử Gauss trên $T - xI$:
$$ d_1 = a_1 - x , \qquad d_i = a_i - x - \frac{b_{i - 1}^{2}}{d_{i - 1}} . $$
Dãy đổi dấu từ $q_{i - 1}$ sang $q_i$ đúng khi $d_i < 0$, nên $\nu(x)$ là số phần tử trụ âm.

::: theorem thm:evc-sturm-count (Số đếm Sturm) {lean="none: chứng minh cần định lý xen kẽ Cauchy cho các ma trận con chính đầu, mà Mathlib không có"}
Cho $T$ là ma trận ba đường chéo đối xứng thực, và cho $x$ là một số thực với $q_i(x) \ne 0$ với $i = 1, \dots, n$. Khi đó $\nu(x)$ là số trị riêng của $T$ nhỏ hơn $x$.
:::

::: proof
Gọi $\nu_i$ là số trị riêng của $T_i$ nhỏ hơn $x$, và $\nu_0 = 0$. Vì $q_i(x) = \prod (\mu - x)$ lấy trên các trị riêng $\mu$ của $T_i$, và không thừa số nào bằng 0, dấu của $q_i(x)$ là $(-1)^{\nu_i}$. Bây giờ $T_{i - 1}$ là $T_i$ bỏ đi hàng và cột cuối, nên theo @cor:man-interlacing, các trị riêng $\mu'_1 \le \dots \le \mu'_{i - 1}$ của $T_{i - 1}$ và $\mu_1 \le \dots \le \mu_i$ của $T_i$ thỏa mãn $\mu_j \le \mu'_j \le \mu_{j + 1}$. Đặt $m = \nu_{i - 1}$. Nếu $m \ge 1$ thì $\mu_m \le \mu'_m < x$, nên $\nu_i \ge m$. Nếu $m + 2 \le i$ thì $\mu_{m + 2} \ge \mu'_{m + 1} \ge x$, nên $\nu_i \le m + 1$. Do đó $\nu_i - \nu_{i - 1}$ bằng 0 hoặc 1, và nó bằng 1 đúng khi $q_{i - 1}(x)$ và $q_i(x)$ trái dấu. Cộng theo $i$ cho $\nu_n = \nu(x)$.
:::

Có một chứng minh thứ hai. Phép khử không chọn trụ viết $T - xI = L D L^{\mathsf T}$ với $D = \operatorname{diag}(d_1, \dots, d_n)$, và theo luật quán tính Sylvester, $D$ và $T - xI$ có cùng số trị riêng âm. Chương trình xử lý một phần tử trụ bằng không bằng cách dời $x$ sang phải một lượng rất nhỏ.

## Phép chia đôi

Vậy trị riêng nhỏ thứ $k$, $\lambda_{(k)}$, nằm dưới $x$ đúng khi $\nu(x) \ge k$. Bắt đầu từ một khoảng $[\ell, h]$ chứa mọi trị riêng, chẳng hạn hợp của các khoảng Gershgorin (@thm:man-gershgorin), và chia đôi nó:

```go file=examples/C1/eigen/eigen.go region=sturm-bisect
for hi-lo > tol {
    mid := (lo + hi) / 2
    if mid <= lo || mid >= hi {
        break // the interval holds no more floating point numbers
    }
    if SturmCount(a, b, mid) >= k {
        hi = mid // at least k eigenvalues lie below mid
    } else {
        lo = mid
    }
}
```

Mỗi bước tốn $O(n)$ flop và thu được một bit, nên khoảng 50 bước cho trị riêng chính xác đến đơn vị làm tròn tương đối so với $\lVert T \rVert$. @fig:evc-sturm cho thấy số đếm như một bậc thang tăng thêm một tại mỗi trị riêng, và các khoảng chia đôi đầu tiên cho $\lambda_{(3)}$.

::: figure fig:evc-sturm {fig=c1-evc-sturm width=0.8}
Số đếm Sturm $\nu(x)$ cho ma trận ba đường chéo $6 \times 6$ có đường chéo $(2, -1, 3, 0, 1, 4)$ và các phần tử ngoài đường chéo bằng 1. Nó tăng thêm một tại mỗi trị riêng (các vạch màu nhấn). Các thanh dưới trục là năm khoảng chia đôi đầu tiên cho trị riêng thứ ba $1.2245$, bắt đầu từ khoảng Gershgorin $[-3, 5]$.
:::

Số đếm tính được là số đếm chính xác của một ma trận ba đường chéo có các phần tử khác các phần tử của $T$ vài đơn vị làm tròn theo nghĩa tương đối. Vậy các trị riêng tính được có sai số cỡ $u \lVert T \rVert$ [@parlett1998]. Phép chia đôi còn có ba ứng dụng khác. Nó chỉ tìm các trị riêng trong một khoảng cho trước, hoặc chỉ tìm $\lambda_{(k)}$. Các trị riêng khác nhau có thể được tìm song song. Và nó cho các phép dịch tốt mà phép lặp nghịch đảo cần để tìm các vectơ riêng (@pit:evc-rqi-target).

## Phương pháp Jacobi

**Phương pháp Jacobi tìm trị riêng** làm việc trên ma trận đối xứng đầy [@jacobi1846]. Mỗi bước là một phép quay $A \mapsto J^{\mathsf T} A J$ trong mặt phẳng của các tọa độ $p$ và $q$ làm $a_{pq}$ bằng không, với góc của @eq:jacobi-angle. A1 chạy nó theo thứ tự tuần hoàn (@alg:jacobi-eigen), và mỗi lượt đi qua tất cả $n(n - 1)/2$ cặp là một [vòng quét]{.idx}. Trong phiên bản Go của chúng ta, một vòng quét là:

```go file=examples/C1/eigen/eigen.go region=jacobi-eig
for p := 0; p < n-1; p++ {
    for q := p + 1; q < n; q++ {
        if a[p][q] == 0 {
            continue
        }
        theta := (a[q][q] - a[p][p]) / (2 * a[p][q])
        t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1)) // the smaller root of t^2 + 2 theta t = 1
        if theta < 0 {
            t = -t
        }
        c := 1 / math.Sqrt(t*t+1)
        rotate(a, V, p, q, c, t*c) // A <- J^T A J makes a_pq zero
    }
}
```

Một phép quay sau lấp đầy các phần tử mà một phép quay trước đã làm bằng không, nên phương pháp không kết thúc. Thước đo tiến triển là $\operatorname{off}(A)$, chuẩn Frobenius của phần ngoài đường chéo.

::: proposition prop:evc-jacobi-off (Tiến triển của một phép quay Jacobi) {lean="none: thư viện này chưa có phép quay Jacobi dưới dạng ma trận, và chứng minh là một phép tính dài"}
Một phép quay làm $a_{pq}$ bằng không cho $\operatorname{off}(A')^{2} = \operatorname{off}(A)^{2} - 2 a_{pq}^{2}$. Nếu $\lvert a_{pq} \rvert$ là phần tử ngoài đường chéo lớn nhất, thì
$$ \operatorname{off}(A')^{2} \le \Bigl( 1 - \frac{2}{n (n - 1)} \Bigr) \operatorname{off}(A)^{2} . $$ {#eq:evc-jacobi-off}
:::

::: proof
Chuẩn Frobenius không đổi dưới $A \mapsto J^{\mathsf T} A J$. Phép quay tác động lên khối $2 \times 2$ ở các hàng và cột $p, q$ như một phép đồng dạng, nên chuẩn Frobenius của khối đó cũng không đổi. Các phần tử ngoài đường chéo của nó đi từ $a_{pq}$ về 0. Vậy $a_{pp}^{2} + a_{qq}^{2}$ tăng thêm $2 a_{pq}^{2}$. Các phần tử đường chéo khác không đổi, và tổng là cố định, nên $\operatorname{off}^{2}$ giảm đi $2 a_{pq}^{2}$. Có $n(n - 1)$ phần tử ngoài đường chéo, nên $\operatorname{off}(A)^{2} \le n(n - 1) a_{pq}^{2}$ với phần tử lớn nhất, điều này cho @eq:evc-jacobi-off.
:::

Cận này chỉ cho sự hội tụ tuyến tính, theo hệ số khoảng $e^{-1/2}$ trong $\operatorname{off}$ cho mỗi $n(n - 1)/2$ phép quay. Việc tìm phần tử lớn nhất tốn $O(n^{2})$, nhiều hơn phép quay, đó là lý do thứ tự tuần hoàn được dùng. Khi $\operatorname{off}(A)$ đã nhỏ so với các khoảng cách giữa các trị riêng, phương pháp tuần hoàn hội tụ bậc hai theo mỗi vòng quét [@wilkinson1965; @golubvanloan2013, Section 8.5]. @fig:evc-jacobi cho thấy cả hai giai đoạn.

::: figure fig:evc-jacobi {fig=c1-evc-jacobi width=0.8}
$\operatorname{off}(A)$ sau mỗi phép quay của phương pháp Jacobi tuần hoàn, với một ma trận đối xứng ngẫu nhiên $8 \times 8$; các đường chấm đánh dấu kết thúc các vòng quét gồm 28 phép quay. Sau mỗi vòng quét, $\operatorname{off}(A)$ bằng $5.4$, $2.6$, $0.29$, $8.4 \cdot 10^{-3}$, $1.5 \cdot 10^{-6}$ và $5 \cdot 10^{-14}$.
:::

Một vòng quét tốn khoảng $6 n^{3}$ phép nhân khi tính cả các vectơ riêng, và thường cần sáu đến mười vòng quét, nên Jacobi chậm hơn phép đưa về ba đường chéo theo sau bởi QR. Nó vẫn tồn tại vì hai lý do. Các phép quay của nó độc lập theo từng nhóm, điều này hợp với các máy song song. Và nó tìm các trị riêng nhỏ của một số ma trận với độ chính xác tương đối cao, trong khi phương pháp QR chỉ cho độ chính xác tuyệt đối [@golubvanloan2013, Section 8.5].

::: check chk:evc-sturm
1. Tính số đếm Sturm tại $x = 0$ cho ma trận ba đường chéo có đường chéo $(1, -2, 1)$ và đường chéo phụ $(1, 1)$.
2. Phép chia đôi bắt đầu trên một khoảng có độ dài 8. Bao nhiêu bước cho một trị riêng chính xác đến $10^{-10}$?
3. Một ma trận đối xứng $3 \times 3$ có $\operatorname{off}(A)^{2} = 6$ và phần tử ngoài đường chéo lớn nhất $a_{12} = \sqrt{2}$. $\operatorname{off}(A')^{2}$ bằng bao nhiêu sau phép quay trong mặt phẳng $(1, 2)$?
:::
