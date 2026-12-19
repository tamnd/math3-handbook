---
title: Ghi chú
source: content/N10-dynamical-systems/13-julia-sets/notes.md
source_hash: "748ba3ad"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1879, Cayley hỏi rằng từ một điểm xuất phát phức cho trước thì phương pháp Newton tìm ra nghiệm nào của một đa thức; ông giải được trường hợp bậc hai và thấy trường hợp bậc ba là khó [@cayley1879]. Năm 1904, Böttcher chứng minh rằng gần $\infty$ một đa thức liên hợp với một ánh xạ lũy thừa [@bottcher1904]. Lý thuyết lặp bắt đầu với các công trình của Julia [@julia1918] và Fatou [@fatou1919], với các họ chuẩn tắc của Montel làm công cụ. Julia viết công trình của mình cho Giải thưởng lớn (Grand Prix) của Viện Hàn lâm Paris năm 1918. Họ chứng minh tính bất biến hoàn toàn, tính trù mật của các chu trình đẩy và của các quỹ đạo ngược, rằng mỗi chu trình hút đều hút một điểm tới hạn, và tính lưỡng phân của @thm:jul-dichotomy. Công trình của Julia đoạt giải. Công trình của Fatou, gồm ba phần dài, xuất hiện cùng lúc, và hai người đã độc lập đạt được nhiều kết quả giống nhau. Định lý Montel về các giá trị bị bỏ qua cho họ công cụ làm cho tập Julia lớn. Sau đó chủ đề này ngủ yên sáu mươi năm. Các hình vẽ bằng máy tính đánh thức nó: Brooks và Matelski vẽ tập các tham số năm 1978 [@brooks1981], và Mandelbrot vẽ và nghiên cứu nó năm 1980 [@mandelbrot1980]. Douady và Hubbard chứng minh rằng $M$ liên thông và xây dựng tổ hợp của nó trong các ghi chép Orsay [@douady1982; @douady1984]. Shishikura chứng minh rằng $\partial M$ có số chiều $2$ [@shishikura1998], và Klebanoff giải thích số $\pi$ trong số bước thoát gần điểm lùi [@klebanoff2001].

## Đi tiếp từ đây

N41, Động lực học chỉnh hình, xét các ánh xạ hữu tỉ trên mặt cầu Riemann với các công cụ của N29. Ở đó tọa độ Böttcher và các tia ngoài mô tả $J_c$ và $M$, định lý Sullivan nói rằng mọi thành phần của tập Fatou cuối cùng đều tuần hoàn, và câu hỏi mở về tính liên thông địa phương của $M$ quay trở lại.

## Sách khác

[@devaney2003] trình bày họ bậc hai trong trường hợp thực và trường hợp phức ở mức của chương này. [@carleson1993] là một giáo trình sau đại học ngắn, và [@milnor2006] là giáo trình chuẩn; cả hai đều chứng minh @thm:jul-dichotomy và định lý Montel về các giá trị bị bỏ qua.

Trong Mathlib [@mathlib2026], `Function.IsFixedPt` là một điểm bất động và `Function.IsFixedPt.iterate` giữ nó bất động dưới các phép lặp, còn `Function.iterate_add_apply` tách $f^{m+n}$ (@exr:jul-lean). `Polynomial.Chebyshev.T_two` và `Polynomial.Chebyshev.T_mul` cho các đa thức Chebyshev đứng sau @thm:jul-chebyshev, và `Polynomial.newtonMap` là ánh xạ Newton của mục cuối. Tập Julia, tập Mandelbrot và tập Fatou chưa có trong Mathlib.
