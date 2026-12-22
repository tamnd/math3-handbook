---
title: Ghi chú
source: content/P4-stochastic-processes/02-countable-chains/notes.md
source_hash: "0e2752b1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Andrei Markov đưa ra các xích vào năm 1906, để chứng tỏ rằng luật số lớn không cần tính độc lập [@markov1906]. Paul và Tatiana Ehrenfest đề xuất mô hình bình của họ vào năm 1907, để giải thích vì sao một hệ quay lại mỗi trạng thái vẫn có thể trông như không thuận nghịch [@ehrenfest1907]. Năm 1921, George Pólya chứng minh rằng bước ngẫu nhiên đơn giản quay lại điểm xuất phát trong một và hai chiều, nhưng không quay lại trong ba chiều [@polya1921]. Bài báo năm 1938 của Wolfgang Doeblin thường được ghi công với lập luận ghép cặp đầu tiên. Lập luận này chứng minh sự hội tụ của các xích hữu hạn bằng cách chạy hai bản sao cho đến khi chúng gặp nhau [@doeblin1938]. Công thức cho thời gian quay lại trung bình về một tập của một dãy dừng, bằng nghịch đảo của xác suất của tập đó, là của Mark Kac [@kac1947]. Năm 1962, K. R. Gabriel và J. Neumann khớp một xích hai trạng thái với lượng mưa hằng ngày ở Tel Aviv [@gabrielneumann1962]. Chương này dùng mô hình của họ với bản ghi của mạng dữ liệu hằng ngày NOAA cho Los Angeles [@noaaghcnd2026; @menne2012].

## Đi tiếp từ đây

Chương 3 quyết định tính hồi quy và tính hồi quy dương bằng các hàm điều hòa và các điều kiện độ trôi, không cần độ đo chuyến đi. Chương 4 hỏi sự hội tụ của @thm:cmc-convergence nhanh đến đâu, và đo nó bằng thời gian trộn. Chương 7 chứng minh định lý đổi mới, định lý cho sự hội tụ của $P^n(x, x)$ chỉ từ phân phối của thời điểm quay lại. N10 xem xích dừng như một hệ động lực, và mục liên kết ở cuối chương này so sánh hai cách nhìn đó.

## Sách khác

James Norris (1997) chứng minh các kết quả của chương này bằng cùng các lập luận chuyến đi, với nhiều ví dụ [@norris1997, Chapter 1]. Rick Durrett (2016) cho một giáo trình ngắn với nhiều bài tập về xích [@durrett2016]. Rick Durrett (2019) trình bày các xích trong Chương 5, với không gian trạng thái tổng quát trong Mục 5.8, và các định lý ergodic trong Chương 6 [@durrett2019].

## Lean

Mathlib có các hạch Markov dưới tên `ProbabilityTheory.IsMarkovKernel`, và một xích trên một tập đếm được là một hạch trên một không gian rời rạc. Tính bất biến là `ProbabilityTheory.Kernel.Invariant`, và cân bằng chi tiết là `ProbabilityTheory.Kernel.IsReversible`, với `ProbabilityTheory.Kernel.IsReversible.invariant` cho P1, @prop:detailed-balance-stationary. @exr:cmc-lean-reversible dùng các định nghĩa này. Thời điểm đầu tiên tại hoặc sau $n$ mà một quá trình đi vào một tập là `MeasureTheory.hittingAfter`. Nó có giá trị $\top$ khi quá trình không bao giờ đi vào tập đó, như $\tau_A = \infty$ ở đây. Luật mạnh là `ProbabilityTheory.strong_law_ae_real`. Mathlib chưa có tính hồi quy, các chuyến đi, tính hồi quy dương hay định lý ergodic cho xích [@mathlib2026].
