---
title: Ghi chú
source: content/P1-probability/05-discrete-distributions/notes.md
source_hash: "5d639e87"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phân phối nhị thức lâu đời như chính lý thuyết xác suất. Jacob Bernoulli nghiên cứu nó trong hai mươi năm, và cuốn sách “Ars conjectandi” của ông ra đời năm 1713, tám năm sau khi ông mất [@bernoulli1713]. Cuốn sách tính các xác suất nhị thức cho các phép thử với xác suất thành công bất kỳ. Nó cũng chứng minh luật số lớn đầu tiên: tỉ lệ thành công trong $n$ phép thử gần với $p$ với một xác suất tiến tới 1. Chương 10 chứng minh lại luật này bằng bất đẳng thức Chebyshev.

Siméon Denis Poisson tìm ra giới hạn của @thm:poisson-limit năm 1837, trong một cuốn sách về xác suất của các phán quyết của tòa án [@poisson1837]. Với ông, đó chỉ là một nhận xét nhỏ về các tổng nhị thức. Ứng dụng của nó đến sáu mươi năm sau. Năm 1898, Ladislaus von Bortkiewicz thu thập các số đếm của những biến cố hiếm, như các vụ tự tử của trẻ em và các cái chết do ngựa đá, và chỉ ra rằng phân phối Poisson khớp với chúng [@bortkiewicz1898]. Ông gọi điều này là luật số nhỏ. Bảng số liệu ngựa đá của ông trở thành ví dụ chuẩn của luật này, và @sec:dl-rare-events làm lại phép khớp của ông.

Năm 1960, Lucien Le Cam đưa ra một cận cho sai số của xấp xỉ Poisson, đúng với mọi $n$ [@lecam1960]. Cận của ông cũng áp dụng cho các phép thử với xác suất thành công khác nhau. Điều này biến “luật biến cố hiếm” thành một định lý với sai số tường minh, không chỉ là một giới hạn.

## Đi tiếp từ đây

Chương 6 cho các phân phối liên tục tương ứng với các phân phối này: phân phối mũ là giới hạn của phân phối hình học, và phân phối gamma đóng vai trò tương tự đối với phân phối nhị thức âm. Chương 7 chứng minh rằng phương sai của các biến độc lập cộng được với nhau, và nhờ đó hoàn tất phương sai của phân phối nhị thức âm. Chương đó cũng chứng minh rằng tổng của các biến Poisson độc lập có phân phối Poisson. Chương 9 cho hàm sinh của mỗi phân phối trong bảng của @sec:dl-table. Chương 11 chỉ ra rằng phân phối nhị thức, sau khi được định tâm và co giãn, tiến tới phân phối chuẩn. Một giáo trình thống kê biến phép so sánh ở @sec:dl-rare-events thành một kiểm định độ phù hợp.

## Đọc thêm

William Feller (1968) trình bày cả sáu phân phối, cùng với bài toán hộp diêm và nhiều ví dụ khác về thời gian chờ [@feller1968]. Joseph Blitzstein và Jessica Hwang (2019) liên hệ các phân phối với nhau qua các câu chuyện, như ở @sec:dl-table [@blitzstein2019]. Charles Grinstead và Laurie Snell (1997) mô phỏng phân phối nhị thức và phân phối Poisson [@grinstead1997]. Geoffrey Grimmett và David Stirzaker (2020) chứng minh giới hạn Poisson và các tính chất của quá trình Poisson [@grimmett2020].

## Lean

Mathlib định nghĩa các phân phối như các độ đo trên $\mathbb{N}$. Phân phối nhị thức là `ProbabilityTheory.binomial n p`, ảnh của $n$ phép thử độc lập qua phép đếm số lần thành công. Ngoài ra còn có `PMF.binomial`, một hàm khối xác suất trên `Fin (n + 1)`. Phân phối hình học `ProbabilityTheory.geometricMeasure p` đếm số lần thất bại trước lần thành công đầu tiên, nên các giá trị của nó bắt đầu từ 0, như @pit:dl-geometric-conventions đã cảnh báo. Phân phối Poisson là `ProbabilityTheory.poissonMeasure r`. Giới hạn Poisson là định lý `ProbabilityTheory.tendsto_choose_mul_pow_of_tendsto_mul_atTop`, được dùng trong @exr:dl-lean-poisson-limit. Phát biểu của nó là một giới hạn của các số thực, với số mũ $n - k$ trong các số tự nhiên, bằng 0 khi $n < k$.
