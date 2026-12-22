---
title: Ghi chú
source: content/P4-stochastic-processes/04-mixing-first-look/notes.md
source_hash: "f0017c32"
translator: agent
reviewed_by: ""
---

## Lịch sử

Việc ghép cặp hai bản sao của một xích bắt nguồn từ Wolfgang Doeblin, và phần ghi chú của P1 kể câu chuyện này. Năm 1986, David Aldous và Persi Diaconis đưa thời điểm dừng vào việc xáo bài, với phép xáo từ trên xuống ngẫu nhiên làm ví dụ [@aldousdiaconis1986]. Năm 1992, Dave Bayer và Persi Diaconis tìm ra xác suất chính xác của mỗi thứ tự sau một số lần xáo kiểu riffle bất kỳ [@bayerdiaconis1992].

Năm 1970, Jeff Cheeger chặn dưới trị riêng dương nhỏ nhất của toán tử Laplace trên một đa tạp compact bằng một hằng số đẳng chu [@cheeger1970]. Năm 1988, Gregory Lawler và Alan Sokal chứng minh một phiên bản cho xích Markov [@lawlersokal1988]. Năm 1989, Alistair Sinclair và Mark Jerrum dùng một phiên bản như vậy để chứng tỏ rằng một số bộ lấy mẫu là nhanh [@sinclair1989]. Thuật toán Metropolis có nguồn gốc từ một bài báo năm 1953 về mô phỏng chất lỏng [@metropolis1953], và Keith Hastings đưa ra dạng tổng quát của nó vào năm 1970 [@hastings1970].

## Đi tiếp từ đây

Các chương tiếp theo của tập này rời các tập hữu hạn và thời gian rời rạc. Chương về xích trong thời gian liên tục thay $P^t$ bằng một nửa nhóm, nơi không có xích nào tuần hoàn và không cần đến tính lười. P14 tiếp nối chương này: các phép ghép cặp sắc hơn, việc so sánh các xích, và cú sụt đột ngột của khoảng cách mà phép xáo bài kiểu riffle cho thấy.

## Sách khác

David Levin, Yuval Peres và Elizabeth Wilmer (2017) đã viết cuốn giáo trình chuẩn về chủ đề này, với nhiều xích hơn nữa [@levin2017]. Bài báo của Aldous và Diaconis (1986) đăng trên tạp chí American Mathematical Monthly [@aldousdiaconis1986].

## Lean

Mathlib có khoảng cách biến phân toàn phần của hai độ đo dưới tên `MeasureTheory.tvDist`, cùng với tính đối xứng và bất đẳng thức tam giác của nó, và @exr:mixt-lean-tv dùng nó. Các nhân khả nghịch là `ProbabilityTheory.Kernel.IsReversible`, và các trị riêng thực của một ma trận đối xứng là `Matrix.IsHermitian.eigenvalues`. Theo chúng tôi biết, Mathlib chưa có thời gian trộn, thời điểm đạt phân phối dừng mạnh hay độ dẫn của xích [@mathlib2026].
