---
title: "Ước lượng M và ước lượng Z"
source: content/P7-mathematical-statistics/05-m-estimators/index.md
source_hash: "627b9d09"
translator: agent
reviewed_by: ""
---

Trong $66$ số đo của Newcomb về thời gian truyền của ánh sáng, có hai giá trị nằm thấp hơn hẳn các giá trị khác (@fig:mzes-newcomb). Khoảng cách từ hai giá trị này đến các giá trị khác ảnh hưởng đến trung bình, nhưng không ảnh hưởng đến trung vị. Chương này đưa ra một lý thuyết chung cho cả hai ước lượng đó và cho nhiều ước lượng khác: mỗi ước lượng là một điểm cao nhất hoặc một không điểm của một trung bình.

::: figure fig:mzes-newcomb {fig=p7-mzes-newcomb width=0.95 panels=2}
Các thời gian truyền của ánh sáng do Newcomb đo, theo đơn vị của mục đầu tiên. (a) Cả $66$ giá trị. (b) Các giá trị lớn hơn $0$, gồm $64$ giá trị, với các đường thẳng tại trung bình $26.21$ và trung vị $27$ của mọi giá trị và tại trung bình $27.75$ của $64$ giá trị này.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- viết một ước lượng dưới dạng một không điểm hoặc một điểm cao nhất của một trung bình trên dữ liệu, và nêu đích của ước lượng đó;
- chứng minh rằng ước lượng là vững, nhờ một cực đại tách biệt, một tập compact hoặc một tiêu chuẩn lồi;
- tìm phân phối giới hạn và sai số chuẩn của ước lượng bằng công thức sandwich, kể cả trong một mô hình sai;
- cải thiện một ước lượng bằng một bước của phương pháp Newton;
- tính hàm ảnh hưởng và điểm sụp đổ;
- chọn ngưỡng của ước lượng Huber, và nói rõ ước lượng này là tốt nhất trong lớp nào;
- ước lượng một kỳ vọng từ dữ liệu có đuôi nặng.

## Kiến thức cần có

Chương 1 và 3: @thm:smod-cumulants, @def:unbi-regular, @lem:unbi-interchange. P1: @thm:hoeffding. P2: @def:desc-mad, @def:desc-trimmed-mean, @prop:desc-median-minimizes, @prop:pest-median-efficiency, @prop:sdist-quantile-asymptotic, @thm:mle-asymptotic-normal, @thm:nlm-gauss-markov, @prop:nlm-sandwich. P3: @prop:slaw-iid-truncation, @thm:lind-multivariate, @thm:lind-lindeberg-feller, @thm:chf-cramer-wold, @thm:wconv-slutsky. N2: @thm:implicit-function. N3: @thm:cmap-banach. N6: @thm:mct-dominated, @prop:lsp-riesz-subsequence.

Trong chương này, $\rho$ là một hàm tổn thất, không phải độ tương hợp của Mục 4.9. Ma trận $\mathbf{1}_k$ là ma trận đơn vị. Mật độ và hàm phân phối của $N(0, 1)$ là $\varphi_0$ và $\Phi$. Chữ $k$ là số chiều của $\theta$, và từ Mục 5.8 trở đi là hằng số của ước lượng Huber.

Các chương trình nằm trong `examples/P7/mest/`.
