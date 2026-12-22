---
title: Ghi chú
source: content/P4-stochastic-processes/07-renewal-theory/notes.md
source_hash: "28876ab0"
translator: agent
reviewed_by: ""
---

## Lịch sử

William Feller nghiên cứu các biến cố lặp lại vào năm 1949. Đó là các biến cố có các khoảng cách nguyên i.i.d., chẳng hạn các lần một xích thăm một trạng thái [@feller1949]. David Blackwell chứng minh vào năm 1948 định lý về số lần đổi mới trong một cửa sổ cho các phân phối không có dạng lưới [@blackwell1948]. Bài tổng quan năm 1958 của Walter Smith cho thấy lý thuyết đã tiến xa đến đâu sau mười năm [@smith1958].

Lý thuyết hàng đợi phát triển song song với nó. Năm 1951, David Kendall quan sát một hàng đợi tại các lần rời đi, nhờ đó một quá trình không có tính chất Markov cho ra một xích Markov [@kendall1951]. Bài báo năm 1953 của ông áp dụng phương pháp này cho các hàng đợi có nhiều người phục vụ [@kendall1953], và bài báo của F. G. Foster về những xích như vậy cũng ra đời cùng năm [@foster1953]. John Little chứng minh $L = \lambda W$ vào năm 1961 [@little1961]. Felix Pollaczek và Aleksandr Khinchine đặt tên cho công thức của độ dài trung bình.

## Đi tiếp từ đây

Chương về xích thời gian liên tục dùng các khoảng cách mũ, khi đó tuổi không đóng vai trò gì. Các không gian trạng thái tổng quát xuất hiện ở phần sau của tập này. Ở đó một xích có thể không bao giờ quay lại một điểm, nên việc cắt thành các chu kỳ cần một ý tưởng mới. Định lý giới hạn trung tâm cũng quay lại dưới một dạng rộng hơn. Tập về các mạng hàng đợi bắt đầu từ định luật Little và từ hàng đợi của Mục 7.7.

## Sách khác

Tập hai của cuốn sách của William Feller (1971) trình bày dài về lý thuyết đổi mới với nhiều ví dụ [@feller1971]. Rick Durrett (2019) chứng minh định lý đổi mới bằng một phép ghép cặp, cùng với định lý then chốt [@durrett2019]. Sean Meyn và Richard Tweedie (2009) trình bày định lý giới hạn trung tâm cho xích trên các không gian trạng thái tổng quát [@meyn2009].

## Lean

Mathlib có luật mạnh số lớn dưới tên `ProbabilityTheory.strong_law_ae_real`, và @exr:renw-lean-slln dùng nó để thu được các thời điểm đổi mới. Chúng tôi chưa biết đến hàm đổi mới, định lý Blackwell hay quá trình tái sinh nào trong Mathlib [@mathlib2026].
