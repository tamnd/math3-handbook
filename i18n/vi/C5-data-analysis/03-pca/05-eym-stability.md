---
title: "Tính ổn định của các thành phần chính"
source: content/C5-data-analysis/03-pca/05-eym-stability.md
source_hash: "80cabe58"
translator: agent
reviewed_by: ""
---

342 con chim cánh cụt là một mẫu của một tổng thể lớn hơn, và 1797 chữ số cũng vậy. Một mẫu khác sẽ cho các vectơ tải khác. Mục này hỏi các hướng mẫu có thể nằm xa các hướng của tổng thể đến đâu.

Giả sử các hàng $x_1, \dots, x_n$ là các lần rút độc lập từ một phân phối trên $\mathbb{R}^p$ với trung bình $\mu$ và ma trận hiệp phương sai $\Sigma$. Trong mục này $\Sigma$ là ma trận hiệp phương sai của phân phối của các hàng, như trong P2, chứ không phải một ma trận các giá trị kỳ dị. Ta giả sử phân phối có mômen bậc bốn hữu hạn. Ma trận hiệp phương sai mẫu $S$ ước lượng $\Sigma$, và $S \to \Sigma$ khi $n \to \infty$ theo luật số lớn. Vậy ta xem $S$ là một nhiễu loạn của $\Sigma$:
$$ S = \Sigma + E , \qquad E = S - \Sigma . $$
Gọi $\lambda_j(\Sigma)$ và $\lambda_j(S)$ là các trị riêng theo thứ tự giảm dần. Gọi $\Gamma_k$ là ma trận chứa $k$ vectơ riêng trực chuẩn đầu tiên của $\Sigma$, tức các hướng chính thật, và $V_k$ là ma trận chứa $k$ vectơ tải đầu tiên của mẫu.

## Trị riêng và không gian con

Các trị riêng thì ổn định. Theo định lý Weyl (@cor:man-weyl), $\lvert \lambda_j(S) - \lambda_j(\Sigma) \rvert \le \lVert E \rVert_2$ với mọi $j$. Các hướng thì là chuyện khác, như C3 đã chỉ ra. Nếu $\lambda_1(\Sigma) = \lambda_2(\Sigma)$, mọi vectơ đơn vị trong mặt phẳng của $\gamma_1$ và $\gamma_2$ đều là một hướng thứ nhất. Khi đó một $E$ nhỏ có thể xoay $v_1$ đến bất kỳ đâu trong mặt phẳng đó. Thứ mà một nhiễu loạn giữ lại được là một không gian con có các trị riêng tách khỏi phần còn lại.

C3 đo khoảng cách giữa hai không gian con cùng số chiều bằng [[canonical-angles|các góc chính tắc]] $\theta_1, \dots, \theta_k$ của chúng (@def:ept-canonical-angles). Ma trận $\sin \Theta$ là ma trận chéo với các phần tử $\sin \theta_i$, và $\lVert \sin \Theta(\Gamma_k, V_k) \rVert_2 = \sin \theta_{\max}$ (@eq:ept-sin-theta). Với $k = 1$ góc này là góc giữa các đường thẳng của $\gamma_1$ và $v_1$, nằm trong $[0, \pi/2]$. Ta so sánh các đường thẳng chứ không so sánh các vectơ, vì dấu của một vectơ tải là tùy ý.

::: theorem thm:eym-direction-stability (Tính ổn định của không gian con chính) {lean="none: Mathlib có các trị riêng của một ma trận Hermite, nhưng không có các góc chính tắc giữa hai không gian con, cũng không có cận Davis-Kahan"}
Cho $\Sigma$ và $S$ là các ma trận đối xứng $p \times p$, $1 \le k < p$, và
$$ \delta = \lambda_k(S) - \lambda_{k+1}(\Sigma) > 0 . $$
Khi đó
$$ \lVert \sin \Theta(\Gamma_k, V_k) \rVert_2 \le \frac{\lVert S - \Sigma \rVert_2}{\delta} . $$ {#eq:eym-stability}
Nếu $g = \lambda_k(\Sigma) - \lambda_{k+1}(\Sigma) > 0$ và $\lVert S - \Sigma \rVert_2 \le g / 2$, thì $\delta \ge g / 2$ và $\lVert \sin \Theta(\Gamma_k, V_k) \rVert_2 \le 2 \lVert S - \Sigma \rVert_2 / g$.
:::

::: proof
Ta áp dụng định lý của Davis và Kahan dưới dạng của C3 (@thm:ept-davis-kahan) với $A = \Sigma$, $E = S - \Sigma$ và $A + E = S$. Lấy $\hat X = V_k$, nên $S V_k = V_k \hat \Lambda_1$ với $\hat \Lambda_1 = \operatorname{diag}(\lambda_1(S), \dots, \lambda_k(S))$. Các phần tử của nó nằm trong $[a, b]$ với $a = \lambda_k(S)$ và $b = \lambda_1(S)$. Tách $\Sigma = [\Gamma_k, \Gamma'] \operatorname{diag}(\Lambda_1, \Lambda_2) [\Gamma_k, \Gamma']^{\mathsf T}$ với $\Lambda_2 = \operatorname{diag}(\lambda_{k+1}(\Sigma), \dots, \lambda_p(\Sigma))$. Mọi trị riêng trong $\Lambda_2$ đều không vượt quá $\lambda_{k+1}(\Sigma) = a - \delta$, nên nó nằm ngoài $(a - \delta, b + \delta)$. Định lý cho $\lVert \sin \Theta(\Gamma_k, V_k) \rVert_2 \le \lVert E V_k \rVert_2 / \delta \le \lVert E \rVert_2 / \delta$.

Khẳng định thứ hai dùng định lý Weyl, và @exr:eym-direction-stability yêu cầu chứng minh nó.
:::

Cận @eq:eym-stability có trị riêng mẫu $\lambda_k(S)$ trong khe $\delta$ của nó. Dạng thứ hai có khe thật $g$. Với các mômen bậc bốn này, định lý giới hạn trung tâm của P2 làm cho các phần tử của $S - \Sigma$ có cấp $1 / \sqrt n$. Khi đó góc có cấp $1 / (g \sqrt n)$: nó giảm chậm theo cỡ mẫu và giảm nhanh theo khe. Với một cụm các trị riêng gần nhau, từng hướng riêng lẻ thì không ổn định, nhưng không gian con của cả cụm thì ổn định khi cụm đó tách khỏi phần còn lại.

## Các mẫu mô phỏng

@fig:eym-stability cho thấy tác động của khe trên dữ liệu mô phỏng. Mỗi ô vẽ 200 mẫu cỡ $n = 50$ từ một phân phối chuẩn trên $\mathbb{R}^2$ với trung bình 0 (hạt giống 20260302). Bên trái $\Sigma = \operatorname{diag}(4, 1)$, với khe $g = 3$, và bên phải $\Sigma = \operatorname{diag}(1.2, 1)$, với $g = 0.2$. Hướng thứ nhất thật là $e_1$ trong cả hai.

::: figure fig:eym-stability {fig=c5-eym-stability width=0.95}
Các hướng chính thứ nhất của 200 mẫu mô phỏng cỡ $n = 50$ từ một phân phối chuẩn với trung bình 0 và ma trận hiệp phương sai $\operatorname{diag}(4, 1)$ (trái) và $\operatorname{diag}(1.2, 1)$ (phải), mỗi hướng được vẽ thành một đoạn thẳng qua gốc tọa độ (hạt giống 20260302). Hướng thứ nhất thật là trục ngang. Góc trung vị với nó là 3.8 độ ở bên trái và 28.3 độ ở bên phải, và các góc lớn nhất là 14.6 và 89.8 độ.
:::

Với khe lớn, mọi hướng mẫu đều nằm trong phạm vi 15 độ quanh $e_1$. Với khe nhỏ, các hướng lang thang trên cả nửa đường tròn, với góc trung vị 28.3 độ và góc lớn nhất 89.8 độ. Chương trình kiểm tra @eq:eym-stability cho mỗi mẫu có $\delta > 0$: cả 200 mẫu ở bên trái và 194 mẫu ở bên phải. Ở bên phải cận này thường lớn hơn 1 và không nói lên điều gì, và đó là câu trả lời trung thực khi khe nhỏ.

## Bootstrap cho chim cánh cụt

Với dữ liệu thật thì $\Sigma$ chưa biết, và thay vào đó bootstrap của P2 [@efron1979] ước lượng độ phân tán của các hướng. Rút 342 con chim có hoàn lại từ 342 con chim cánh cụt, chuẩn hóa lại mẫu lấy lại, và tính vectơ tải thứ nhất của nó. Rồi ghi lại góc giữa đường thẳng của nó và đường thẳng của $v_1$. Với 1000 mẫu lấy lại (hạt giống 20260303), góc trung vị là 1.8 độ và phân vị 95 là 4.3 độ.

Vậy vectơ tải thứ nhất $v_1 = (0.455, -0.400, 0.576, 0.548)$ của chim cánh cụt được xác định tốt. Điều này khớp với @thm:eym-direction-stability: khe $\lambda_1 - \lambda_2 = 2.754 - 0.773$ là lớn so với sai số lấy mẫu của một ma trận tương quan của 342 con chim. Với các chữ số, các khe giữa những trị riêng kề nhau như $\lambda_9 = 40.31$ và $\lambda_{10} = 37.01$ là nhỏ. Từng vectơ tải riêng lẻ sau vài vectơ đầu tiên thì mong manh, và chỉ có thể tin vào bao tuyến tính của nhiều vectơ trong số đó.

::: check chk:eym-stability
1. Vì sao ta đo góc giữa các đường thẳng của hai vectơ tải chứ không phải giữa các vectơ?
2. Cho $g = 1$ và $\lVert S - \Sigma \rVert_2 = 0.1$. @thm:eym-direction-stability cho cận nào đối với $\sin \theta_{\max}$?
3. Nếu $\lambda_1(\Sigma) = \lambda_2(\Sigma) > \lambda_3(\Sigma)$, đối tượng nào được tính từ $S$ là ổn định?
:::
