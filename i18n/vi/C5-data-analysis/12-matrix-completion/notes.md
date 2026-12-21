---
title: "Ghi chú"
source: content/C5-data-analysis/12-matrix-completion/notes.md
source_hash: "d130ab54"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. von Neumann chứng minh bất đẳng thức vết năm 1937, trong một bài báo về các chuẩn bất biến unita của ma trận, trong đó có chuẩn hạt nhân [@vonneumann1937]. M. Fazel chứng minh trong luận án năm 2002 của bà rằng chuẩn hạt nhân là bao lồi của hạng trên quả cầu đơn vị của chuẩn phổ, và dùng nó làm một phương pháp kinh nghiệm cho các bài toán hạng nhỏ nhất [@fazel2002]. N. Srebro, J. Rennie và T. Jaakkola phạt các nhân tử của một ma trận điểm đánh giá bằng chuẩn vết năm 2004, dưới dạng biến phân của @thm:mcp-variational [@srebro2005].

E. Candès và B. Recht chứng minh năm 2009 rằng cực tiểu hóa chuẩn hạt nhân hoàn thiện được một ma trận phi kết hợp từ ít phần tử ngẫu nhiên [@candes2009]. E. Candès và T. Tao cải thiện số mẫu cần thiết và chỉ ra rằng nó gần với số nhỏ nhất có thể [@candes2010]. B. Recht đưa ra chứng minh ngắn đứng sau @thm:mcp-recovery năm 2011 [@recht2011]. J.-F. Cai, E. Candès và Z. Shen đưa ra ngưỡng hóa giá trị kỳ dị như một thuật toán hoàn thiện ma trận [@caicandesshen2010], và R. Mazumder, T. Hastie và R. Tibshirani đưa ra soft-impute cùng đường đi theo tham số phạt của nó [@mazumder2010].

Giải Netflix từ 2006 đến 2009 đòi hỏi một cách hoàn thiện tốt hơn cho một ma trận gồm khoảng 100 triệu điểm đánh giá. Những người thắng giải dùng các mô hình nhân tử được khớp bằng bình phương tối thiểu luân phiên và bằng các bước gradient, mà Y. Koren, R. Bell và C. Volinsky mô tả [@koren2009]. E. Candès, X. Li, Y. Ma và J. Wright chứng minh năm 2011 việc khôi phục một phần hạng thấp và một phần thưa [@candes2011]. R. Ge, J. Lee và T. Ma chỉ ra năm 2016 rằng một bài toán hoàn thiện ma trận dạng nhân tử không có cực tiểu địa phương giả [@ge2016].

## Đi tiếp từ đây

Tập C12 Toán học của học máy nghiên cứu các mô hình nhân tử cho điểm đánh giá và hỏi vì sao hạ gradient trên các nhân tử tìm được các nghiệm có chuẩn hạt nhân nhỏ mà không cần số hạng phạt. Tập C26 Đại số tuyến tính số ngẫu nhiên tính các SVD lớn của soft-impute bằng các bản phác. Tập C4 Tối ưu hóa cung cấp các toán tử gần kề và phương pháp nhân tử hướng luân phiên mà chương này dùng.

## Sách khác

M. Wainwright [@wainwright2019] trình bày việc ước lượng các ma trận hạng thấp bằng chuẩn hạt nhân, với các cận sai số khi có nhiễu và khi lấy mẫu ngẫu nhiên. R. Vershynin [@vershynin2018] chứng minh một cận cho hoàn thiện ma trận từ sự tập trung của các ma trận ngẫu nhiên. T. Hastie, R. Tibshirani và J. Friedman [@hastie2009] đặt phân tích giá trị kỳ dị và các ứng dụng của nó bên cạnh các phương pháp khác của học thống kê.
