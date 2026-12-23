---
title: Phương pháp gradient liên hợp
source: content/C1-numerical-analysis/08-iterative-methods/06-itm-cg.md
source_hash: "0d0e688c"
translator: agent
reviewed_by: ""
---

Trong $n$ chiều, phương pháp gradient liên hợp cần nhiều nhất $n$ bước trong số học chính xác, và Hestenes và Stiefel đã trình bày phương pháp này vào năm 1952 như một phương pháp trực tiếp [@hestenes1952]. Với các hệ thưa lớn, điều quan trọng là sai số thường đã nhỏ từ rất lâu trước bước $n$.

## Phương pháp

Tập A2 đã giới thiệu [[conjugate-gradient|phương pháp gradient liên hợp]] (@eq:nla-cg). Nó bắt đầu từ $x_0 = 0$, $r_0 = p_0 = b$, và di chuyển theo các hướng $p_k$ trực giao theo A: $p_j^{\mathsf T} A p_k = 0$ với $j \ne k$. Mỗi bước là một phép tìm kiếm theo đường @eq:itm-line-search dọc theo $p_k$, và hướng mới là phần dư mới cộng với một bội của hướng cũ. Trong Go, với một toán tử $A$ cho dưới dạng một hàm:

```go file=examples/C1/iterative/iterative.go region=cg
for k := 1; k <= maxSteps && res[k-1] > tol; k++ {
    A(p, ap)
    alpha := rr / dot(p, ap)
    for i := range x {
        x[i] += alpha * p[i]
        r[i] -= alpha * ap[i]
    }
    rrNew := dot(r, r)
    beta := rrNew / rr
    for i := range p {
        p[i] = r[i] + beta*p[i] // the next direction, A-orthogonal to the earlier ones
    }
    rr = rrNew
    res = append(res, math.Sqrt(rr)/nb)
}
```

Một bước tốn một phép nhân với $A$, hai tích trong và ba phép cập nhật dạng $y \leftarrow y + \alpha x$. Với bài toán mẫu, chi phí này khoảng $6n + 4n + 6n = 16n$ flop, gấp đôi chi phí một bước SOR, và phương pháp lưu bốn vectơ.

Sự kiện chính từ Tập A2 là @thm:nla-cg-optimal: $x_k$ là điểm của [[krylov-subspace|không gian con Krylov]] $\mathcal{K}_k(A, b) = \operatorname{span}\{b, Ab, \dots, A^{k - 1} b\}$ có sai số theo chuẩn A nhỏ nhất. Một điểm của $\mathcal{K}_k$ là $q(A) b$ với một đa thức $q$ bậc nhỏ hơn $k$, và sai số của nó là
$$ x^{*} - q(A) b = x^{*} - q(A) A x^{*} = p(A) x^{*} , \qquad p(t) = 1 - t q(t) . $$
Các đa thức $p$ sinh ra theo cách này đúng là các đa thức bậc không quá $k$ với $p(0) = 1$. Gọi tập này là $\mathcal{P}_k$.

::: proposition prop:itm-cg-polynomial (Phương pháp gradient liên hợp và các đa thức) {lean="none: chứng minh cần tính tối ưu của phương pháp gradient liên hợp trong không gian Krylov, và nó dài"}
Cho $A$ đối xứng xác định dương với các trị riêng $\lambda_1, \dots, \lambda_n$, và $e_k = x^{*} - x_k$ là sai số của phương pháp gradient liên hợp, với $e_0 = x^{*}$. Khi đó
$$ \lVert e_k \rVert_A = \min_{p \in \mathcal{P}_k} \lVert p(A) e_0 \rVert_A \le \Bigl( \min_{p \in \mathcal{P}_k} \max_{i} \lvert p(\lambda_i) \rvert \Bigr) \lVert e_0 \rVert_A . $$ {#eq:itm-cg-minmax}
:::

::: proof
Đẳng thức là @thm:nla-cg-optimal cùng với mô tả các sai số ở trên. Để có bất đẳng thức, viết $e_0 = \sum_i c_i q_i$ theo các vectơ riêng trực chuẩn. Khi đó $p(A) e_0 = \sum_i c_i p(\lambda_i) q_i$, và
$$ \lVert p(A) e_0 \rVert_A^{2} = \sum_i \lambda_i c_i^{2} p(\lambda_i)^{2} \le \max_i p(\lambda_i)^{2} \sum_i \lambda_i c_i^{2} = \max_i p(\lambda_i)^{2} \, \lVert e_0 \rVert_A^{2} . $$
:::

Vậy phương pháp gradient liên hợp tốt bằng đa thức tốt nhất với $p(0) = 1$ nhỏ trên các trị riêng. Hệ quả đầu tiên là sự kết thúc sau hữu hạn bước.

::: corollary cor:itm-cg-distinct (Ít trị riêng phân biệt) {lean="none: chứng minh cần cận đa thức của phương pháp gradient liên hợp, mà thư viện này chưa phát biểu"}
Nếu $A$ chỉ có $d$ trị riêng phân biệt $\mu_1, \dots, \mu_d$ thì phương pháp gradient liên hợp cho $x_d = x^{*}$ trong số học chính xác.
:::

::: proof
Đa thức $p(t) = \prod_{j = 1}^{d} (1 - t/\mu_j)$ có bậc $d$, $p(0) = 1$ và $p(\mu_j) = 0$ với mọi $j$. Theo @eq:itm-cg-minmax, $\lVert e_d \rVert_A = 0$.
:::

Ví dụ: ma trận đơn vị cộng với một ma trận hạng $r$, $A = I + B$ với $B$ đối xứng nửa xác định dương hạng $r$, có nhiều nhất $r + 1$ trị riêng phân biệt. Phương pháp gradient liên hợp giải một hệ như vậy sau nhiều nhất $r + 1$ bước, dù $n$ là bao nhiêu.

Phản ví dụ: phương pháp gradient liên hợp không phải là một phương pháp cho các ma trận đối xứng không xác định dương. Với $A = \operatorname{diag}(1, -1)$ và $b = (1, 1)$, bước đầu tiên có $p_0^{\mathsf T} A p_0 = 1 - 1 = 0$ ở mẫu số, và phương pháp đổ vỡ. Với các hệ như vậy, người ta dùng các phương pháp như MINRES, chúng cực tiểu hóa phần dư thay vào đó [@saad2003].

## Cận Chebyshev

Nếu ta chỉ biết trị riêng nhỏ nhất và lớn nhất, lựa chọn tốt nhất trong @eq:itm-cg-minmax là một đa thức Chebyshev được dời, đa thức của Chương 4 nhỏ nhất trên một khoảng.

::: theorem thm:itm-cg-chebyshev (Cận sai số của phương pháp gradient liên hợp) {lean="none: chứng minh cần cận đa thức của phương pháp gradient liên hợp và độ lớn của các đa thức Chebyshev ngoài khoảng, và nó dài"}
Cho $A$ đối xứng xác định dương với số điều kiện $\kappa = \lambda_n/\lambda_1 > 1$. Khi đó
$$ \lVert e_k \rVert_A \le 2 \left( \frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} \right)^{k} \lVert e_0 \rVert_A . $$ {#eq:itm-cg-bound}
:::

::: proof
Cho $T_k$ là đa thức Chebyshev bậc $k$ (@def:bap-chebyshev-t). Ánh xạ $t \mapsto s(t) = (\lambda_n + \lambda_1 - 2t)/(\lambda_n - \lambda_1)$ biến $[\lambda_1, \lambda_n]$ lên $[-1, 1]$ và biến $0$ thành
$$ \sigma = \frac{\lambda_n + \lambda_1}{\lambda_n - \lambda_1} = \frac{\kappa + 1}{\kappa - 1} > 1 . $$
Vậy $p(t) = T_k(s(t)) / T_k(\sigma)$ thuộc $\mathcal{P}_k$, và $\lvert p(\lambda_i) \rvert \le 1/T_k(\sigma)$ với mọi $i$, vì $\lvert T_k \rvert \le 1$ trên $[-1, 1]$. Theo @eq:bap-chebyshev-outside, $T_k(\sigma) \ge \frac{1}{2} (\sigma + \sqrt{\sigma^{2} - 1})^{k}$. Bây giờ
$$ \sigma^{2} - 1 = \frac{4\kappa}{(\kappa - 1)^{2}} , \qquad \sigma + \sqrt{\sigma^{2} - 1} = \frac{\kappa + 1 + 2\sqrt{\kappa}}{\kappa - 1} = \frac{(\sqrt{\kappa} + 1)^{2}}{(\sqrt{\kappa} + 1)(\sqrt{\kappa} - 1)} = \frac{\sqrt{\kappa} + 1}{\sqrt{\kappa} - 1} . $$
Vậy $\max_i \lvert p(\lambda_i) \rvert \le 2 \bigl( (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1) \bigr)^{k}$, và @eq:itm-cg-minmax cho cận cần tìm.
:::

So sánh với phương pháp đường dốc nhất. Ở đó hệ số mỗi bước là $(\kappa - 1)/(\kappa + 1) \approx 1 - 2/\kappa$. Ở đây nó là $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1) \approx 1 - 2/\sqrt{\kappa}$. Để giảm sai số theo chuẩn A $1/\varepsilon$ lần, cận này cần khoảng
$$ k \approx \frac{\sqrt{\kappa}}{2} \ln \frac{2}{\varepsilon} $$ {#eq:itm-cg-steps}
bước. Với $\kappa = 10^{4}$ và $\varepsilon = 10^{-8}$, số bước khoảng 960, so với khoảng $10^{5}$ của phương pháp đường dốc nhất.

Với bài toán mẫu, $\kappa \approx 4/(\pi^{2} h^{2})$, nên $\sqrt{\kappa} \approx 2/(\pi h)$ và $k \approx \ln(2/\varepsilon) / (\pi h)$. Số bước tăng như $h^{-1}$, như với SOR với $\omega$ tốt nhất, nhưng không cần tham số. Với $m = 16, 32, 64, 128$, mã Go cần 28, 59, 119 và 239 bước để giảm phần dư $10^{8}$ lần. Số bước gấp đôi khi $h$ giảm một nửa, như cận đã nói, nhưng nhỏ hơn khoảng ba lần.

Cận này chỉ dùng $\lambda_1$ và $\lambda_n$, và nó là trường hợp xấu nhất trên mọi phổ trong $[\lambda_1, \lambda_n]$. @fig:itm-cg-bound cho thấy hai phổ với $\kappa = 1{,}000$. Khi các trị riêng dồn về hai đầu khoảng như các điểm Chebyshev, sai số bám sát cận. Khi chúng trải đều, sai số lúc đầu đi theo cận rồi giảm nhanh hơn. Thực chất, phương pháp đã loại bỏ các trị riêng ở hai đầu, và phần còn lại có số điều kiện nhỏ hơn. Đây là [sự hội tụ trên tuyến tính]{.idx}.

::: figure fig:itm-cg-bound {fig=c1-itm-cg-bound width=0.85}
Sai số tương đối theo chuẩn A của phương pháp gradient liên hợp với hai ma trận chéo cấp 500 có $\kappa = 1{,}000$ và $b$ là vectơ gồm toàn số một, so với cận @eq:itm-cg-bound (nét đứt). Với các trị riêng dồn về cả hai đầu của $[1, 1{,}000]$ như các điểm Chebyshev (màu nhấn), sai số ở gần cận. Với các trị riêng trải đều (màu đen), nó đạt $10^{-8}$ sớm hơn cận hơn 30 bước.
:::

## Cụm và các giá trị ngoại lai

Cách nhìn qua đa thức cho biết nhiều hơn cận. Giả sử phần lớn các trị riêng nằm trong một khoảng nhỏ $[a, b]$, và một vài giá trị lớn, $\mu_1, \dots, \mu_r$, nằm bên ngoài. Lấy một đa thức triệt tiêu tại các giá trị ngoại lai và là một đa thức Chebyshev trên $[a, b]$:
$$ p(t) = \prod_{j = 1}^{r} \Bigl( 1 - \frac{t}{\mu_j} \Bigr) \cdot \frac{T_{k - r}(s(t))}{T_{k - r}(s(0))} , $$
với $s$ là ánh xạ biến $[a, b]$ lên $[-1, 1]$. Trên $[a, b]$, thừa số thứ nhất có giá trị tuyệt đối không quá 1, vì $0 < t < \mu_j$. Vậy sau $r$ bước, cận diễn biến như thể số điều kiện là $b/a$ (@exr:itm-cg-cluster). Mỗi giá trị ngoại lai tốn vài bước. @fig:itm-clusters cho thấy điều này. Cả hai ma trận có $\kappa = 100$. Với phổ trải trên $[1, 100]$, phương pháp gradient liên hợp cần khoảng 80 bước cho tám chữ số. Với 390 trị riêng trong $[1, 1.2]$ và mười giá trị ngoại lai đến 100, nó cần ít hơn 20 bước.

::: figure fig:itm-clusters {fig=c1-itm-clusters width=0.85}
Phương pháp gradient liên hợp trên hai ma trận chéo cấp 400 có $\kappa = 100$. Màu đen: các trị riêng trải đều trên $[1, 100]$. Màu nhấn: 390 trị riêng trong $[1, 1.2]$ và 10 giá trị ngoại lai giữa 5 và 100. Ma trận có cụm cần khoảng mười bước để xử lý các giá trị ngoại lai và sau đó hội tụ như thể $\kappa$ bằng 1.2.
:::

Đây là lý do của mục tiếp theo. Nếu ta biến đổi được hệ sao cho các trị riêng của nó tụ thành cụm, phương pháp gradient liên hợp trở nên nhanh.

::: pitfall pit:itm-cg-rounding
Trong dấu phẩy động, các phần dư mất tính trực giao sau một số bước, và phương pháp không kết thúc ở bước $n$. Với các ma trận có $\kappa$ lớn và các trị riêng lớn tách biệt rõ, phương pháp được tính có thể cần nhiều bước hơn hẳn phương pháp chính xác, vì nó tìm thấy cùng một trị riêng ngoại lai nhiều lần. Một phân tích cẩn thận cho thấy phương pháp được tính hoạt động như phương pháp chính xác trên một ma trận lớn hơn có các trị riêng nằm trong các cụm rất nhỏ quanh các trị riêng của $A$ [@greenbaum1997; @meurantstrakos2006]. Vậy cận @eq:itm-cg-bound vẫn đúng trong thực tế, sai khác một độ trễ, nhưng @cor:itm-cg-distinct thì không.
:::

::: pitfall pit:itm-cg-stopping
Sai số theo chuẩn A, đại lượng mà lý thuyết kiểm soát, không có sẵn trong lúc chạy. Mã dừng khi $\lVert r_k \rVert_2 / \lVert b \rVert_2$ nhỏ. Vì $\lVert e_k \rVert_2 \le \lVert A^{-1} \rVert_2 \lVert r_k \rVert_2$, một phần dư nhỏ cho một sai số tương đối có thể lớn hơn đến $\kappa$ lần. Phần dư cũng có thể tăng trong một số bước trong khi sai số theo chuẩn A giảm.
:::

::: check chk:itm-cg
1. Một ma trận đối xứng xác định dương có các trị riêng 1, 1, 2, 2, 2 và 5. Trong số học chính xác, phương pháp gradient liên hợp kết thúc sau bao nhiêu bước?
2. Dùng @eq:itm-cg-steps để ước lượng số bước với $\kappa = 100$ và $\varepsilon = 10^{-6}$.
3. Vì sao cận @eq:itm-cg-bound vô dụng với một ma trận có $\kappa = 10^{12}$ nhưng chỉ có ba trị riêng phân biệt?
:::
