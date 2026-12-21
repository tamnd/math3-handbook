---
title: "Hai loại phun trào"
source: content/C5-data-analysis/08-mixture-models/01-gmm-opening.md
source_hash: "50e45e4b"
translator: agent
reviewed_by: ""
---

Viết $x_1, \dots, x_{299}$ cho các thời gian chờ của @fig:gmm-opening, tính bằng phút. Trung bình của chúng là 72.31 và độ lệch chuẩn của chúng là 13.87, với số chia $n$. Một mô hình chuẩn đơn lẻ $\mathcal{N}(\mu, \sigma^2)$ đặt đỉnh của nó tại trung bình, nơi biểu đồ tần suất có một chỗ lõm. Log hợp lý của nó tại điểm cực đại là $-1210.49$.

## Một mô hình có loại ẩn

Mỗi lần phun $i$ có một loại $z_i \in \{1, 2\}$, và loại của các lần phun khác nhau là độc lập với $P(z_i = j) = \pi_j$. Biết loại $j$ của nó, thời gian chờ $x_i$ có phân phối chuẩn với trung bình $\mu_j$ và phương sai $\sigma_j^2$. Theo công thức xác suất toàn phần, khi đó thời gian chờ có mật độ
$$ f(x) = \pi_1 \, f(x; \mu_1, \sigma_1^2) + \pi_2 \, f(x; \mu_2, \sigma_2^2) , $$ {#eq:gmm-two}
trong đó $f(x; \mu, \sigma^2)$ là mật độ chuẩn. Mô hình có năm tham số: một trọng số, vì $\pi_2 = 1 - \pi_1$, hai trung bình và hai phương sai.

Phép khớp hợp lý cực đại của @eq:gmm-two cho 299 thời gian chờ là
$$ \pi_1 = 0.3076 , \quad \mu_1 = 54.20 , \quad \sigma_1 = 4.95 , \qquad \pi_2 = 0.6924 , \quad \mu_2 = 80.36 , \quad \sigma_2 = 7.51 . $$
Log hợp lý của nó là $-1157.54$, cao hơn $52.95$ so với log hợp lý của mô hình chuẩn đơn lẻ, với cái giá là thêm ba tham số.

Loại là một tính chất của mô hình, và dữ liệu không bao giờ cho thấy nó. Azzalini và Bowman nghiên cứu cách các thời gian chờ và các thời lượng của những lần phun liên tiếp phụ thuộc vào nhau [@azzalini1990], và hai loại là một bản tóm tắt thô của sự phụ thuộc đó.

## Hai bài toán dễ và một bài toán khó

Khi biết các loại, bài toán tách thành hai mẫu chuẩn, và các ước lượng của P2 áp dụng cho từng mẫu.

Khi biết các tham số, công thức Bayes cho xác suất để lần phun $i$ thuộc loại 1, biết thời gian chờ của nó:
$$ P(z_i = 1 \mid x_i) = \frac{\pi_1 \, f(x_i; \mu_1, \sigma_1^2)}{\pi_1 \, f(x_i; \mu_1, \sigma_1^2) + \pi_2 \, f(x_i; \mu_2, \sigma_2^2)} . $$
Với các tham số đã khớp và một thời gian chờ 65 phút, xác suất này là 0.336.

Bài toán thật không có cả loại lẫn tham số. Thuật toán EM luân phiên giữa hai bài toán dễ, và @sec:gmm-em chứng minh rằng mỗi vòng đều nâng hàm hợp lý.

::: check chk:gmm-opening
1. Trong mô hình @eq:gmm-two với các giá trị đã khớp, bao nhiêu phần trăm số lần phun có thời gian chờ thuộc loại dài?
2. Vì sao một đường cong chuẩn đơn lẻ khớp kém với các thời gian chờ, dù nó có đúng trung bình và phương sai?
3. Thời gian chờ 54 phút nằm tại trung bình của loại ngắn. Xác suất để nó đến từ loại ngắn có bằng 1 không? Vì sao có hoặc vì sao không?
:::
