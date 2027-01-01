---
title: Dịch bệnh ngẫu nhiên
source: content/C23-mathematical-biology/05-stochastic-epidemics/index.md
source_hash: "2f06f5a0"
translator: agent
reviewed_by: ""
---

Chương 4 theo dõi một dịch bệnh bằng các phương trình vi phân, và một điểm xuất phát cho một con số ca bệnh. Trong một thị trấn thật, mỗi lần lây nhiễm là một việc của may rủi. Một người đang nhiễm hồi phục trước khi gặp bất kỳ ai thì kết thúc dịch bệnh ngay lập tức. Chương này để cho may rủi quyết định mỗi lần tiếp xúc và mỗi lần hồi phục. Khi đó quy mô cuối cùng là một số ngẫu nhiên, và ta hỏi phân phối của nó. Trong một thị trấn lớn, phân phối này tách thành hai phần. Với xác suất $q^m$ dịch bệnh vẫn nhỏ, và trong trường hợp còn lại nó lây nhiễm cho một tỉ phần gần với nghiệm $z$ của phương trình quy mô cuối cùng của Chương 4.

Các công cụ là một vài cách dựng chính xác và các định lý giới hạn. Cách dựng của Sellke viết quy mô cuối cùng như lần cắt đầu tiên của hai bậc thang ngẫu nhiên, và cho phân phối chính xác của nó bằng một hệ tam giác. Một quá trình phân nhánh mô tả giai đoạn đầu, và cho xác suất $q$ của một đợt bùng phát nhỏ, xác suất này phụ thuộc vào toàn bộ phân phối của thời gian lây nhiễm. Một định lý giới hạn trung tâm cho cỡ của các độ lệch của một đợt bùng phát lớn. Định lý Kurtz cho thấy vì sao các phương trình của Chương 4 đúng với các thị trấn lớn trên một khoảng thời gian cố định. Cuối cùng, một bệnh lây nhiễm không để lại miễn dịch lâu dài thì biến mất trong mọi thị trấn, nhưng thời gian trung bình tăng theo hàm mũ với cỡ của thị trấn. @fig:epst-extinction cho thấy xác suất của một đợt bùng phát lớn với hai phân phối có cùng $R_0$.

::: figure fig:epst-extinction {fig=c23-epst-extinction width=0.7}
Xác suất $1 - q$ của một đợt bùng phát lớn từ một ca bệnh, theo $R_0$, với một thời gian lây nhiễm có phân phối mũ và với một thời gian lây nhiễm hằng số. Với thời gian hằng số, $1 - q$ bằng tỉ phần cuối cùng $z$ của một đợt bùng phát lớn. Dưới $R_0 = 1$ cả hai xác suất đều bằng 0.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa mô hình dịch bệnh ngẫu nhiên chuẩn, và chứng minh rằng cách dựng của Sellke bằng các ngưỡng và áp lực có cùng phân phối với nó;
- tính phân phối chính xác của quy mô cuối cùng từ một hệ tam giác, và giải thích vì sao phép tính cần các phân số chính xác;
- chứng minh định lý ngưỡng: với $R_0 > 1$ một đợt bùng phát lớn có xác suất $1 - q^m$ trong giới hạn, và với $R_0 \le 1$ quy mô cuối cùng vẫn bị chặn theo xác suất;
- tính $q$ cho phân phối mũ và phân phối hằng số, và chứng minh rằng phân phối hằng số cho khả năng lớn nhất của một đợt bùng phát lớn;
- chứng minh một luật số lớn và một định lý giới hạn trung tâm cho quy mô cuối cùng khi các ca bệnh đầu tiên là một tỉ phần dương của thị trấn;
- chứng minh định lý Kurtz cho các xích Markov phụ thuộc mật độ, với một cận cỡ $n^{-1/2}$ trên một khoảng thời gian cố định;
- tính thời gian trung bình đến khi sự lây nhiễm biến mất của xích SIS, và chứng minh rằng thời gian này vẫn bị chặn với $\lambda < 1$ và tăng theo hàm mũ theo $n$ với $\lambda > 1$.

## Kiến thức cần có

Từ Chương 4 bạn cần [[sir-model|mô hình SIR]], [[final-size-equation|phương trình quy mô cuối cùng]] và [[basic-reproduction-number|số sinh sản cơ bản]]. Từ P1 bạn cần [[exponential-distribution|phân phối mũ]] và [[convergence-in-distribution|sự hội tụ theo phân phối]]. Từ P3 bạn cần [[kolmogorov-strong-law|luật mạnh số lớn]], [[martingale|martingale]], [[optional-stopping-theorem|định lý dừng tùy chọn]] và [[doob-maximal-inequality|bất đẳng thức Doob]]. Từ P4 bạn cần [[poisson-point-process|quá trình Poisson]], các [[minimal-chain|xích tối tiểu]] trong thời gian liên tục cùng các martingale của chúng, và [[branching-process|quá trình phân nhánh]] cùng [[extinction-probability|xác suất tuyệt chủng]], [[total-progeny|tổng số con cháu]] của nó và [[reed-frost-model|mô hình Reed-Frost]]. Từ P2 bạn cần định lý Glivenko-Cantelli, và từ N4 bạn cần [[gronwall-inequality|bất đẳng thức Grönwall]].
