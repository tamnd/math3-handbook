---
title: Ghi chú
source: content/P3-probability-theory/12-markov-processes/notes.md
source_hash: "43d8196b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Andrei Markov đưa ra các xích năm 1906, để chỉ ra rằng luật số lớn không cần tính độc lập [@markov1906]. Năm 1909, Agner Krarup Erlang phát hiện rằng các cuộc gọi tới một tổng đài điện thoại đến theo một dòng Poisson, và các công trình sau đó của ông về thời gian chờ đã khởi đầu lý thuyết hàng đợi [@erlang1909]. Năm 1931, Andrey Kolmogorov xây dựng các quá trình Markov thời gian liên tục qua các hàm chuyển của chúng, và rút ra các phương trình xuôi và ngược [@kolmogorov1931b]. Năm 1949, Cassius Ionescu Tulcea chứng minh rằng các hạch tương thích xác định một phân phối trên không gian tích, không cần điều kiện nào trên các không gian [@ionescutulcea1949]. Năm 1977, Daniel Gillespie biến cách dựng bằng xích nhảy thành một phương pháp mô phỏng chuẩn cho các phản ứng hóa học [@gillespie1977].

## Đi tiếp từ đây

Chương 13 dựng chuyển động Brown, một quá trình Markov thời gian liên tục có quỹ đạo liên tục, và chứng minh tính Markov của nó tại các thời điểm cố định. P4 chứng minh tính Markov mạnh của nó. P4 cũng nghiên cứu các xích thời gian liên tục trên các tập vô hạn, sự bùng nổ, các quá trình đổi mới và các mạng hàng đợi, còn P6 nghiên cứu các quá trình khuếch tán. N16 chứng minh định lý ergodic, định lý cho các trung bình theo thời gian của một xích dừng.

## Sách khác

James Norris (1997) trình bày các xích thời gian rời rạc và thời gian liên tục với cách dựng bằng xích nhảy của chương này, cùng nhiều ứng dụng [@norris1997, Chapters 1 to 3]. John Kingman (1993) là một cuốn sách ngắn về các quá trình Poisson trên các không gian tổng quát, với định lý tô màu [@kingman1993]. David Levin, Yuval Peres và Elizabeth Wilmer (2017) nghiên cứu các xích hữu hạn hội tụ nhanh đến mức nào [@levin2017]. Rick Durrett (2019) trình bày các xích Markov tổng quát và tính Markov mạnh của chúng [@durrett2019, Chapter 5].

## Lean

Mathlib có hạch dưới dạng `ProbabilityTheory.Kernel`, với lớp `ProbabilityTheory.IsMarkovKernel` cho @def:mkv-kernel. Phép hợp thành là `ProbabilityTheory.Kernel.comp`, và thể hiện `IsMarkovKernel.comp` cho @prop:mkv-kernel-compose. Định lý Ionescu-Tulcea là `ProbabilityTheory.Kernel.traj`, dựng phân phối của toàn bộ quỹ đạo từ một dãy các hạch. Phân phối Poisson là `ProbabilityTheory.poissonMeasure`, với `poissonMeasure_conv_poissonMeasure` và `IndepFun.hasLaw_add_poissonMeasure` cho các tổng, được dùng trong @exr:mkv-lean-poisson-sum. Mathlib không có cấu trúc cho xích Markov, và không có quá trình Poisson, ma trận Q hay tính Markov mạnh.
