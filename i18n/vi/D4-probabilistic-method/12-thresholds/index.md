---
title: "Ngưỡng, họ trải và chứng minh giả thuyết Kahn-Kalai"
source: content/D4-probabilistic-method/12-thresholds/index.md
source_hash: "6f683a51"
translator: agent
reviewed_by: ""
---

Chọn mỗi bộ ba trong $\binom{n}{3}$ bộ ba của $[n]$ với xác suất $p$, một cách độc lập. Với những giá trị $p$ nào thì các bộ ba được chọn chứa một cặp ghép hoàn hảo, tức là một tập gồm $n/3$ bộ ba rời nhau phủ $[n]$? @fig:kkc-opening cho câu trả lời của một chương trình với $n = 6$, $9$ và $12$. Khi $n$ lớn, câu hỏi này được gọi là bài toán Shamir. Bài toán còn mở cho tới năm 2008, khi A. Johansson, J. Kahn và V. Vu tìm ra bậc của câu trả lời [@johanssonkahnvu2008].

::: figure fig:kkc-opening {fig=d4-kkc-opening width=1}
Xác suất để một siêu đồ thị $3$-đều ngẫu nhiên trên $n$ đỉnh có một cặp ghép hoàn hảo, theo xác suất $p$ của mỗi bộ ba. Với $n = 6$, đường cong là công thức chính xác $1 - (1 - p^2)^{10}$, cắt mức $1/2$ tại $p = 0.259$. Với $n = 9$ và $n = 12$, mỗi đường cong là tỉ lệ các mẫu có một cặp ghép hoàn hảo trong $20000$ mẫu (hạt giống 2026), và hai đường này cắt mức $1/2$ gần $p = 0.145$ và $p = 0.090$.
:::

Phép đếm cho hai cận dễ. Có $n!/\big(6^{n/3} (n/3)!\big)$ cặp ghép hoàn hảo, và mỗi cặp ghép có mặt với xác suất $p^{n/3}$. Số trung bình các cặp ghép này nhỏ hơn $1$ khi $p$ nhỏ hơn khoảng $2e^2/n^2$, và khi đó khó có một cặp ghép hoàn hảo. Nhưng mỗi đỉnh cũng phải nằm trong một bộ ba được chọn. Số trung bình các đỉnh không nằm trong bộ ba được chọn nào là $n (1 - p)^{\binom{n-1}{2}}$, và số này lớn cho tới khi $p$ vào khoảng $2 \ln n / n^2$. Cận thứ hai lớn hơn cận thứ nhất một thừa số cỡ $\ln n$, và Johansson, Kahn và Vu đã chứng minh rằng nó cho đúng bậc.

Năm 2007, J. Kahn và G. Kalai đưa ra một dự đoán táo bạo cho mọi tính chất tăng [@kahnkalai2007]. Cận lấy từ trung bình của các số đếm, khi được chọn theo cách tốt nhất, không bao giờ thấp hơn ngưỡng thật quá một thừa số lôgarit. Họ gọi cận tốt nhất này là ngưỡng kỳ vọng. Năm 2022, J. Park và H. T. Pham chứng minh giả thuyết này bằng một chứng minh dài vài trang [@parkpham2024].

@sec:kkc-opening và @sec:kkc-expectation định nghĩa xác suất tới hạn $p_c(\mathcal{F})$ và ngưỡng kỳ vọng $q(\mathcal{F})$, với $q(\mathcal{F}) \le p_c(\mathcal{F})$. @sec:kkc-conjecture phát biểu giả thuyết và dạng phân số của nó. @sec:kkc-park-pham chứng minh $p_c(\mathcal{F}) \le 16 \, q(\mathcal{F}) \big( \lfloor \log_2 \ell(\mathcal{F}) \rfloor + 1 \big)$, trong đó $\ell(\mathcal{F})$ là kích thước lớn nhất của một phần tử tối tiểu. @sec:kkc-consequences suy ra các ngưỡng của chu trình Hamilton, của cặp ghép hoàn hảo trong siêu đồ thị và của cây khung, sai khác một thừa số hằng. @sec:kkc-sunflowers bàn về các hoa hướng dương, mà các cận gần đây của chúng dùng cùng một ý tưởng, và @sec:kkc-open liệt kê những gì còn mở.

## Mục tiêu

Sau chương này, bạn có thể:

- tính $\mu_p(\mathcal{F})$ và xác suất tới hạn của một họ tăng nhỏ, và tìm ngưỡng kỳ vọng của nó từ các phủ của nó;
- chứng minh $q(\mathcal{F}) \le q_f(\mathcal{F}) \le p_c(\mathcal{F})$, và chặn trên $q(\mathcal{F})$ bằng một độ đo trải;
- chứng minh định lý của Park và Pham bằng bổ đề đếm cho các mảnh, với các hằng số tường minh;
- suy ra các cận trên cho ngưỡng của chu trình Hamilton, của cặp ghép hoàn hảo trong siêu đồ thị đều và của cây khung có bậc bị chặn;
- chứng minh cận của Erdős và Rado cho hoa hướng dương, và giải thích mối liên hệ giữa hoa hướng dương và họ trải;
- kiểm tra từng bước của chứng minh bằng một chương trình trên các họ nhỏ.

## Kiến thức cần có

Từ F1, bạn cần [[power-set|tập lũy thừa]] (@def:power-set). Từ P1, bạn cần cận hợp (@thm:union-bound) và bất đẳng thức Markov (@thm:markov-inequality). Từ D1, bạn cần [[perfect-matching|cặp ghép hoàn hảo]] (@def:perfect-matching), [[hamiltonian-cycle|chu trình Hamilton]] (@def:hamiltonian-cycle), [[spanning-tree|cây khung]] (@def:spanning-tree) và bài toán người sưu tầm phiếu (@prop:coupon-collector). Từ Chương 1, bạn cần [[uniform-hypergraph|siêu đồ thị đều]] (@def:fmm-hypergraph). Từ Chương 4, bạn cần [[binomial-random-graph|đồ thị ngẫu nhiên nhị thức]] $G(n, p)$ (@def:gnp-model), các [[monotone-graph-property|tính chất đồ thị tăng]] (@def:gnp-monotone, @prop:gnp-monotone-coupling), [[threshold-function|hàm ngưỡng]] (@def:gnp-threshold) và định lý của Bollobás và Thomason (@thm:gnp-bollobas-thomason). Từ Chương 8, bạn cần các [[up-set|họ tăng]] (@def:corr-up-set) và độ đo tích $\mu_p$ (@eq:corr-product).
