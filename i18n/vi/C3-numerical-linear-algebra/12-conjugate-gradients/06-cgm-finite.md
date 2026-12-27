---
title: CG trong dấu phẩy động
source: content/C3-numerical-linear-algebra/12-conjugate-gradients/06-cgm-finite.md
source_hash: "edc4d84e"
translator: agent
reviewed_by: ""
---

Phép dẫn xuất của @sec:cgm-derivation dùng tính trực giao của các phần dư, và phép làm tròn phá hủy nó. Theo định lý của Paige (@thm:arn-paige), các vectơ Lanczos mất tính trực giao ngay khi một giá trị Ritz hội tụ. Theo @thm:cgm-lanczos-cg, các phần dư của CG là các vectơ Lanczos, nên CG thừa hưởng điều này.

## Sự chậm trễ

@fig:cgm-finite chạy CG trên một ma trận đường chéo cấp 48 với các trị riêng của Strakoš, $\lambda_i = 0.1 + \tfrac{i - 1}{47} (100 - 0.1) \, 0.875^{48 - i}$. Chúng dồn lại gần 0.1 và thưa ra gần 100. Với trực giao hóa lại đầy đủ các phần dư, cách mô phỏng số học chính xác, sai số đạt $10^{-8}$ tại bước 47. Không có nó, CG cần 90 bước. Ở mức $10^{-4}$, số bước là 40 và 60.

::: figure fig:cgm-finite {fig=c3-cgm-finite width=0.85}
Chuẩn năng lượng của sai số của CG trong độ chính xác kép trên ma trận đường chéo Strakoš cấp 48, với trực giao hóa lại đầy đủ (đứt nét) và không có nó. Số bước để đạt $10^{-8}$ là 47 và 90.
:::

CG trong dấu phẩy động vẫn hội tụ, nhưng muộn hơn. Mỗi lần một giá trị Ritz hội tụ tới một trị riêng lớn, sự mất tính trực giao làm một bản sao thứ hai của nó xuất hiện vài bước sau đó. Khi đó đa thức $p_k$ của @eq:cgm-ritz-poly dành hai nghiệm, hoặc nhiều hơn, cho một trị riêng, và các nghiệm nó cần ở nơi khác đến muộn hơn.

## Định lý của Greenbaum

A. Greenbaum đã tìm ra một mô hình giải thích định lượng sự chậm trễ này.

::: theorem thm:cgm-greenbaum (Greenbaum) {lean="none: một phát biểu về sai số làm tròn trong dấu phẩy động với các khoảng có độ rộng không xác định, và cuốn sách không có mô hình dấu phẩy động trong Lean"}
Chạy $k$ bước CG trong dấu phẩy động trên $A x = b$. Khi đó có một ma trận đối xứng xác định dương $\hat A$, nói chung có cấp lớn hơn, với các trị riêng nằm trong những khoảng nhỏ quanh các trị riêng của $A$. Cũng có một vế phải $\hat b$ sao cho CG chính xác trên $\hat A \hat x = \hat b$ cho các chuẩn phần dư gần với các chuẩn được tính trong $k$ bước này. Độ rộng của các khoảng tiến tới 0 cùng với đơn vị làm tròn $u$.
:::

Ta không chứng minh định lý này; @exr:cgm-greenbaum phác thảo chứng minh của [@greenbaum1989]. Trong thực nghiệm, độ rộng là một bội vừa phải của $u \lVert A \rVert$. Nhiều trị riêng của $\hat A$ gần một trị riêng của $A$ tác động như một cụm hẹp. Một cụm hẹp chỉ tác động như một trị riêng khi sai số còn lớn so với $C\delta$ của @prop:cgm-cluster. Ở đây $C$ rất lớn, nên CG đặt một nghiệm gần mỗi bản sao, và mỗi bản sao tốn một bước. Đó là sự chậm trễ. Mô hình này cũng cho thấy các cận bằng min-max của @eq:cgm-minmax trên những khoảng nhỏ vẫn đúng trong dấu phẩy động, với các khoảng thay cho các điểm [@meurantstrakos2006].

@fig:cgm-greenbaum xét các trị riêng của ma trận Lanczos $J_{120}$, được dựng theo @thm:cgm-lanczos-cg từ 120 bước CG trên ma trận Strakoš. Mỗi trị riêng của $A$ có ít nhất một bản sao trong số đó, cách nó không quá $10^{-8}$. 24 trị riêng nhỏ nhất có đúng một bản sao, và số bản sao tăng theo $\lambda_i$ tới 7 cho hai trị riêng lớn nhất. 7 bản sao của $\lambda_{48} = 100$ nằm cách nó không quá $5 \cdot 10^{-13}$, chưa tới 50 đơn vị $u \lVert A \rVert$. Khoảng mười trong 120 trị riêng có khoảng cách lớn hơn $10^{-8}$ tới mọi $\lambda_i$; con số chính xác phụ thuộc vào cách làm tròn của máy.

::: figure fig:cgm-greenbaum {fig=c3-cgm-greenbaum width=0.85}
Các trị riêng của $J_{120}$ từ CG trên ma trận Strakoš. (a) Số trị riêng nằm trong phạm vi $10^{-8}$ của mỗi $\lambda_i$: một với $i \le 24$, tăng tới 7 với $i = 47, 48$. (b) 7 bản sao của $\lambda_{48} = 100$, biểu diễn bằng các hiệu $\theta - 100$ theo đơn vị $10^{-13}$.
:::

## Ước lượng sai số trong khi chạy

Chuẩn phần dư thì rẻ, nhưng nó không phải là chuẩn năng lượng của sai số. Một đồng nhất thức ngắn cho ta một ước lượng.

::: theorem thm:cgm-error-estimate (Sai số từ các hệ số) {lean="none: đẳng thức nói về các hệ số và phần dư của hệ thức truy hồi CG, và phép lặp CG không được mô hình hóa trong Lean"}
Trong số học chính xác, với $k \ge 0$ và $d \ge 1$,
$$ \lVert e_k \rVert_A^{2} - \lVert e_{k + d} \rVert_A^{2} = \sum_{j = k}^{k + d - 1} \alpha_j \lVert r_j \rVert^{2} . $$ {#eq:cgm-estimate}
:::

::: proof
Từ $e_j = e_{j + 1} + \alpha_j p_j$,
$$ \lVert e_j \rVert_A^{2} = \lVert e_{j + 1} \rVert_A^{2} + 2 \alpha_j p_j^{\mathsf T} A e_{j + 1} + \alpha_j^{2} p_j^{\mathsf T} A p_j . $$
Ở đây $A e_{j + 1} = r_{j + 1}$ trực giao với $p_j \in \mathcal{K}_{j + 1}$, và $\alpha_j p_j^{\mathsf T} A p_j = \lVert r_j \rVert^{2}$. Vậy $\lVert e_j \rVert_A^{2} - \lVert e_{j + 1} \rVert_A^{2} = \alpha_j \lVert r_j \rVert^{2}$. Lấy tổng theo $j$.
:::

Khi $\lVert e_{k + d} \rVert_A$ nhỏ hơn nhiều so với $\lVert e_k \rVert_A$, tổng này là một ước lượng dưới của $\lVert e_k \rVert_A^{2}$, biết được trễ $d$ bước. Strakoš và Tichý đã chỉ ra rằng đồng nhất thức này đúng trong dấu phẩy động, sai khác những số hạng nhỏ, vì mỗi bước của chứng minh chỉ dùng tính trực giao cục bộ giữa các vectơ liên tiếp [@strakostichy2002].

::: algorithm alg:cgm-error-estimate (Ước lượng sai số với độ trễ $d$)
1. chạy @alg:cgm-cg và giữ lại $\alpha_j$ và $\lVert r_j \rVert^{2}$
2. sau bước $k + d$: $\nu_k \leftarrow \bigl( \sum_{j = k}^{k + d - 1} \alpha_j \lVert r_j \rVert^{2} \bigr)^{1/2}$
3. dừng khi $\nu_k \le \mathrm{tol} \cdot \nu_0$, và trả về $x_{k + d}$
:::

```go file=examples/C3/cg/cg.go region=estimate
for k := 0; k+d <= len(alpha); k++ {
    s := 0.0
    for j := k; j < k+d; j++ {
        s += alpha[j] * rr[j]
    }
    est = append(est, math.Sqrt(s))
}
```

@fig:cgm-estimate so sánh ước lượng với $d = 4$ với sai số thật trên bài toán mẫu với $m = 31$. Ước lượng không bao giờ vượt quá sai số, và tỉ số của chúng nằm giữa 0.59 và 1 khi sai số còn trên $10^{-10}$.

::: figure fig:cgm-estimate {fig=c3-cgm-estimate width=0.85}
Chuẩn năng lượng của sai số của CG trên bài toán mẫu với $m = 31$ (nét liền) và ước lượng @eq:cgm-estimate của nó với $d = 4$ (đứt nét), cả hai chia cho $\lVert e_0 \rVert_A$. Ước lượng nằm dưới sai số và trong phạm vi thừa số 0.59 của nó.
:::

Quy tắc thông thường dừng khi $\lVert r_k \rVert \le \mathrm{tol} \, \lVert b \rVert$. Vì $\lVert e \rVert_A^{2} = r^{\mathsf T} A^{-1} r$ nằm giữa $\lVert r \rVert^{2}/\lambda_n$ và $\lVert r \rVert^{2}/\lambda_1$,
$$ \frac{\lVert e_k \rVert_A}{\lVert e_0 \rVert_A} \le \sqrt{\kappa} \, \frac{\lVert r_k \rVert}{\lVert r_0 \rVert} . $$ {#eq:cgm-stop}
Vậy quy tắc phần dư có thể dừng quá sớm theo thừa số $\sqrt{\kappa}$, hoặc quá muộn. C1 đã bàn về điều này trong @pit:itm-cg-stopping. Ước lượng @eq:cgm-estimate đo chính đại lượng mà CG cực tiểu hóa.

::: check chk:cgm-finite
1. Vì sao sự mất tính trực giao xuất hiện trước tiên ở các trị riêng lớn của ma trận Strakoš?
2. Vì sao tổng trong @eq:cgm-estimate là một cận dưới của $\lVert e_k \rVert_A^{2}$?
3. Chứng minh hai bất đẳng thức $\lVert r \rVert^{2}/\lambda_n \le \lVert e \rVert_A^{2} \le \lVert r \rVert^{2}/\lambda_1$.
:::
