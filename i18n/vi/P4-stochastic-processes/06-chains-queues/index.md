---
title: Xích Markov thời gian liên tục và hàng đợi
source: content/P4-stochastic-processes/06-chains-queues/index.md
source_hash: "6ab8640a"
translator: agent
reviewed_by: ""
---

Một đường dây điện thoại nhận $40$ cuộc gọi mỗi giờ, một cuộc gọi kéo dài trung bình $3$ phút, và có ba nhân viên trả lời. Mỗi nhân viên bận trong hai phần ba thời gian. Bao nhiêu phần người gọi sẽ nghe thông báo rằng mọi nhân viên đều bận? Số người gọi (@fig:ctq-opening) là một xích Markov thời gian liên tục, và phân phối dừng của nó cho câu trả lời $\frac49$.

::: figure fig:ctq-opening {fig=p4-ctq-opening width=1.0}
Số người gọi, đang chờ hoặc đang được phục vụ, trong một ngày mô phỏng dài mười giờ với $\lambda = 40$ và $\mu = 20$ mỗi giờ, hạt giống numpy $6$. Phía trên đường nét đứt ở mức $3$, mọi nhân viên đều bận và người gọi phải chờ.
:::

P3 đã dựng những xích như vậy trên các tập trạng thái hữu hạn, từ một xích nhảy và các đồng hồ mũ. Chương này làm việc trên các tập đếm được. Khi đó xuất hiện một hiện tượng mới: xích có thể thực hiện vô hạn bước nhảy trong một thời gian hữu hạn. Nửa sau của chương áp dụng lý thuyết cho các hàng đợi nhiều người phục vụ và cho các mạng hàng đợi.

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy. Mọi dữ liệu của chương này đều là dữ liệu mô phỏng.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng một xích trên một tập đếm được từ các tốc độ của nó, và quyết định xem nó có thể bùng nổ không;
- viết phương trình lùi và phương trình tiến của một xích, và nói khi nào chúng có duy nhất một nghiệm;
- tính các xác suất chuyển bằng phép đều hóa;
- tìm phân phối dừng, các thời gian quay lại trung bình và dáng điệu dài hạn của một xích;
- tính số nhân viên mà một trung tâm cuộc gọi cần, bằng công thức Erlang;
- đảo thời gian của một xích dừng, và dùng điều này cho các lần rời đi của một hàng đợi và cho các mạng.

## Kiến thức cần có

Từ P3, Chương 12, bạn cần [[q-matrix|ma trận Q]], [[jump-chain|xích nhảy]] và các [[holding-time|thời gian lưu]], [[poisson-process|quá trình Poisson]] và [[mm1-queue|hàng đợi M/M/1]]. Từ P1 bạn cần [[exponential-distribution|phân phối mũ]] và tính không nhớ của nó. Từ Chương 2 của cuốn sách này bạn cần tính [[positive-recurrent-state|hồi quy dương]], độ đo chuyến đi và định lý hội tụ cho các xích thời gian rời rạc. Hai bài tập dùng sự kiện rằng các [[supermartingale|martingale trên]] không âm thì hội tụ (P3, Chương 11).
