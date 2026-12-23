---
title: "Vượt ra ngoài các thành phần chính"
source: content/C5-data-analysis/03-pca/07-eym-beyond.md
source_hash: "984d3588"
translator: agent
reviewed_by: ""
---

Mục này cho thấy ba cách dùng và giới hạn của phương pháp. Biểu đồ kép vẽ các hàng và các biến trong cùng một hình. Mô hình xác suất biến các thành phần chính thành một mô hình thống kê có hàm hợp lý. Một điểm ngoại lai cho thấy một hàng xấu duy nhất có thể dịch chuyển các thành phần xa đến đâu.

## Biểu đồ kép

Cho $Z$ là dữ liệu chim cánh cụt đã chuẩn hóa của Chương 1 của tập này, một ma trận $342 \times 4$ có các cột với trung bình 0 và phương sai 1. Cho $Z = U \Sigma V^{\mathsf T}$ là SVD rút gọn của nó, với $\lambda_j = \sigma_j^2 / 341$. Theo @thm:eym-mirsky-approximation xấp xỉ hạng 2 tốt nhất là $U_2 \Sigma_2 V_2^{\mathsf T}$, và ta tách nó thành hai thừa số:
$$ Z \approx G H^{\mathsf T} , \qquad G = \sqrt{n - 1} \, U_2 , \qquad H = V_2 \Lambda_2^{1/2} , $$ {#eq:eym-biplot}
với $\Lambda_2 = \operatorname{diag}(\lambda_1, \lambda_2)$. Hàng $i$ của $G$ là $g_i = (z_{i1} / \sqrt{\lambda_1}, z_{i2} / \sqrt{\lambda_2})$, tức hai điểm được co giãn về phương sai 1. Hàng $j$ của $H$ là $h_j = (\sqrt{\lambda_1} v_{j1}, \sqrt{\lambda_2} v_{j2})$, tức các vectơ tải đã co giãn.

Một **biểu đồ kép** vẽ $n$ điểm $g_i$ và $p$ mũi tên $h_j$ trong cùng một mặt phẳng. K. Gabriel đưa nó ra năm 1971 [@gabriel1971]. Tích vô hướng $g_i^{\mathsf T} h_j$ xấp xỉ giá trị đã chuẩn hóa $z_{ij}$ của biến $j$ tại hàng $i$. Theo @eq:eym-reconstruction-error, sai số bình phương của cả hình là
$$ \lVert Z - G H^{\mathsf T} \rVert_F^2 = (n - 1)(\lambda_3 + \lambda_4) = 161.54 , $$
tức 11.84 phần trăm của $\lVert Z \rVert_F^2 = 341 \cdot 4$.

Vì $Z^{\mathsf T} Z / (n - 1)$ là ma trận tương quan $R$, ta có $H H^{\mathsf T} \approx R$. Mỗi $h_j$ có độ dài không vượt quá 1, và $h_j$ chứa các hệ số tương quan của biến $j$ với hai điểm. Trong @fig:eym-penguins các mũi tên của chiều dài vây và khối lượng cơ thể gần như trùng nhau. Tích vô hướng 0.870 của chúng gần với hệ số tương quan 0.871. Với mỏ thì hình kém hơn: tích vô hướng là $-0.134$ so với hệ số tương quan $-0.235$, vì phần lớn biến thiên của chúng nằm trong các thành phần bị bỏ đi.

::: figure fig:eym-penguins {fig=c5-eym-penguins width=0.85}
Biểu đồ kép của 342 con chim cánh cụt đã chuẩn hóa: mỗi con chim nằm tại $g_i$, với một dấu cho mỗi loài, và mỗi biến là một mũi tên $h_j$. Các vectơ tải là $v_1 = (0.455, -0.400, 0.576, 0.548)$ và $v_2 = (0.597, 0.798, 0.002, 0.084)$ cho chiều dài mỏ, độ sâu mỏ, chiều dài vây và khối lượng cơ thể. Các mũi tên là $(0.755, 0.525)$, $(-0.664, 0.701)$, $(0.956, 0.002)$ và $(0.910, 0.074)$. Hai thành phần giữ 88.16 phần trăm phương sai.
:::

Trục thứ nhất là kích cỡ: vây, khối lượng và chiều dài mỏ chỉ sang phải, và những con Gentoo to lớn nằm ở đó. Trục thứ hai là cái mỏ. Chiều dài và độ sâu mỏ đều chỉ lên trên, và những con Chinstrap, với mỏ dài và sâu, nằm ở phía trên. Vậy thành phần thứ hai, mà quy tắc Kaiser và phân tích song song bỏ đi, lại tách được một loài. Một quy tắc chọn $k$ trả lời một câu hỏi, còn một biểu đồ kép có thể trả lời một câu hỏi khác.

## Các thành phần chính xác suất

Các thành phần chính được định nghĩa bằng hình học chứ không bằng một mô hình. M. Tipping và C. Bishop đưa ra một mô hình mà ước lượng hợp lý cực đại của nó là SVD [@tipping1999].

::: definition def:eym-ppca (Các thành phần chính xác suất)
Cho $1 \le q < p$. Mô hình **phân tích thành phần chính xác suất** với $q$ nhân tố nói rằng một hàng là
$$ x = \mu + W y + \varepsilon , $$ {#eq:eym-ppca}
với $\mu \in \mathbb{R}^p$, $W \in \mathbb{R}^{p \times q}$, $y \sim N(0, I_q)$ và $\varepsilon \sim N(0, \sigma^2 I_p)$ độc lập, và $\sigma^2 > 0$.
:::

::: lean def:eym-ppca
:::

Tên này thường được rút gọn thành PCA xác suất. Theo mô hình, $x$ có [[multivariate-normal-distribution|phân phối chuẩn nhiều chiều]] $N(\mu, C)$ với $C = W W^{\mathsf T} + \sigma^2 I_p$. Ở đây $C$ là ma trận hiệp phương sai của phân phối của các hàng, như trong P2. Vectơ $y$ chứa $q$ nhân tố ẩn, và nhiễu $\varepsilon$ có cùng phương sai theo mọi hướng. Thay $W$ bằng $W R$ với một ma trận trực giao $R$ không làm thay đổi $C$, nên chỉ có thể ước lượng không gian cột của $W$.

::: theorem thm:eym-ppca (Tipping và Bishop) {lean="none: Mathlib has no maximum likelihood theory for the normal model with the covariance W W^T + sigma^2 I"}
Cho $x_1, \dots, x_n$ là các lần rút độc lập từ mô hình @eq:eym-ppca. Cho $S_n = X_c^{\mathsf T} X_c / n$ có các trị riêng $\lambda_1 \ge \dots \ge \lambda_p$ và các vectơ riêng trực chuẩn $v_1, \dots, v_p$, với $\lambda_q > \lambda_{q+1}$ và $\lambda_{q+1} + \dots + \lambda_p > 0$, để $\hat \sigma^2 > 0$ ở dưới. Khi đó một [[maximum-likelihood-estimator|ước lượng hợp lý cực đại]] của $(\mu, W, \sigma^2)$ là
$$ \hat \mu = \bar x , \qquad \hat \sigma^2 = \frac{\lambda_{q+1} + \dots + \lambda_p}{p - q} , \qquad \hat W = V_q \bigl( \Lambda_q - \hat \sigma^2 I_q \bigr)^{1/2} R , $$ {#eq:eym-ppca-mle}
với $\Lambda_q = \operatorname{diag}(\lambda_1, \dots, \lambda_q)$ và $R \in \mathbb{R}^{q \times q}$ trực giao bất kỳ. Mọi ước lượng hợp lý cực đại đều có dạng này.
:::

Ta phát biểu định lý mà không chứng minh, và @exr:eym-ppca dẫn ra nó. Ước lượng dùng số chia $n$ của hợp lý cực đại, nên các trị riêng của nó bằng $(n - 1)/n$ lần các trị riêng của $S$. Phương sai nhiễu $\hat \sigma^2$ là trung bình của phương sai trên các hướng bị bỏ đi. Cột $j$ của $\hat W$ là vectơ tải $v_j$ được co giãn theo phương sai $\lambda_j - \hat \sigma^2$ vượt trên mức nhiễu. Với dữ liệu chim cánh cụt đã chuẩn hóa và $q = 2$, $\hat \sigma^2 = 0.2362$.

Mô hình mang lại các công cụ của thống kê. Hai giá trị của $q$ có thể được so sánh qua hàm hợp lý của chúng. Các phần tử bị thiếu có thể được xử lý bằng thuật toán EM, vì mô hình cho phân phối của phần bị thiếu khi biết phần còn lại. Khi $\sigma^2 \to 0$, trung bình của $y$ khi biết $x$ tiến tới $q$ điểm đầu tiên, mỗi điểm chia cho $\sqrt{\lambda_j}$.

## Một điểm ngoại lai

@thm:eym-mirsky-approximation đo sai số bằng một tổng bình phương, hoặc bằng một chuẩn khác của các giá trị kỳ dị. Một điểm nằm xa các điểm khác có bình phương khoảng cách lớn, nên nó kéo các thành phần về phía mình. @fig:eym-outlier cho thấy điều này trên dữ liệu mô phỏng.

::: figure fig:eym-outlier {fig=c5-eym-outlier width=0.75}
Năm mươi điểm mô phỏng từ một phân phối chuẩn với độ lệch chuẩn 2 và 0.6 theo các hướng 30 và 120 độ (xám, hạt giống 20260304), và một điểm thêm vào tại $(2, -12)$ (màu nhấn). Hướng chính thứ nhất của 50 điểm nằm ở 32.8 độ (đường liền). Khi có điểm ngoại lai nó xoay tới 55.6 độ (đường nét đứt), tức xoay 22.8 độ.
:::

Một điểm trong 51 điểm xoay hướng thứ nhất đi 22.8 độ. Phương sai thứ hai tăng từ 0.28 lên 2.31, nên điểm ngoại lai còn bịa ra một chiều thứ hai. Một hàng duy nhất có thể dịch chuyển các thành phần xa bao nhiêu tùy ý, nên điểm sụp đổ của phương pháp là $1/n$, dần về 0.

Hai họ phương pháp giải quyết vấn đề này. Họ thứ nhất là phân tích thành phần chính bền vững. Nó thay $S$ bằng một ước lượng của ma trận hiệp phương sai mà các điểm ngoại lai ít làm dịch chuyển, hoặc nó tách ma trận dữ liệu thành một phần hạng thấp và một phần thưa gồm các sai số thô. Phép tách này dùng chuẩn hạt nhân của @cor:eym-nuclear như một thay thế lồi cho hạng, và Chương 12 của tập này phát biểu nó. Họ thứ hai, phân tích thành phần độc lập, đòi hỏi nhiều hơn các điểm không tương quan. Nó tìm các hướng mà theo đó các điểm độc lập và xa phân phối chuẩn, và nó thường bắt đầu từ các điểm thành phần chính đã làm trắng.

Tập C12 Toán học của học máy đưa các ý tưởng này đi xa hơn, chẳng hạn với các nhân thay cho các tích vô hướng của @prop:eym-gram-trick. Tập C30 Phân tích dữ liệu tôpô gặp lại phép co giãn cổ điển khi nó vẽ dữ liệu mà hình dạng quan trọng hơn tọa độ.

::: check chk:eym-beyond
1. Trong một biểu đồ kép của dữ liệu đã chuẩn hóa, vì sao độ dài của mỗi mũi tên $h_j$ không vượt quá 1?
2. Theo mô hình @eq:eym-ppca với $p = 5$ và $q = 2$, các trị riêng của $S_n$ là 6, 3, 1, 1 và 1. Hãy tìm $\hat \sigma^2$ và bình phương độ dài các cột của $\hat W$.
3. Vì sao một điểm ngoại lai dịch chuyển các thành phần nhiều hơn một hàng có sai số nhỏ?
:::
