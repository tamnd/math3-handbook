---
title: "Ghi chú"
source: content/D7-extremal-combinatorics/09-polynomial-method/notes.md
source_hash: "8b5e0f43"
translator: agent
reviewed_by: ""
---

## Lịch sử

Định lý của C. Chevalley năm 1935 [@chevalley1935] và cận của Schwartz và Zippel là những ứng dụng sớm của bậc của một đa thức vào phép đếm. N. Alon, S. Friedland và G. Kalai dùng các đa thức trên các trường hữu hạn cho các đồ thị con chính quy năm 1984 [@alonfriedland1984]. N. Alon và Z. Füredi phủ hình lập phương năm 1993 [@alonfuredi1993]. Năm 1999, Alon phát biểu Nullstellensatz tổ hợp thành một công cụ riêng, với nhiều ứng dụng [@alon1999]. Định lý của J. Olson về các nhóm có cấp là một lũy thừa của một số nguyên tố có từ năm 1969 [@olson1969].

B. Davis và D. Maclagan kể câu chuyện về trò chơi với 81 lá bài [@davismaclagan2003]. R. Meshulam đưa giải tích Fourier vào bài toán tập mũ năm 1995 [@meshulam1995], và M. Bateman và N. Katz tiến thêm một bước năm 2012 [@batemankatz2012]. Tháng 5 năm 2016, E. Croot, V. Lev và P. Pach công khai bài báo của họ về $\mathbb{Z}_4^n$ [@crootlevpach2017]. Cũng trong tháng đó, J. Ellenberg và D. Gijswijt độc lập với nhau tìm ra cách dùng bổ đề này cho $\mathbb{F}_3^n$, và họ cùng công bố kết quả [@ellenberggijswijt2017]. T. Tao đưa ra dạng đối xứng trong một bài viết trên blog ngày 18 tháng 5 năm 2016 [@tao2016slice]. E. Naslund và W. Sawin dùng dạng này cho hoa hướng dương trong cùng năm [@naslundsawin2017].

Các cận dưới có lịch sử riêng. Y. Edel xây dựng các tập mũ lớn dưới dạng hợp của các tích [@edel2004], và F. Tyrrell tiếp tục công trình này [@tyrrell2023]. Ba tập của @ex:capm-dimension-150 là một ví dụ cho dạng đơn giản nhất của phương pháp. Các kỷ lục về sau đến từ những phép tìm kiếm bằng máy tính [@romeraparedes2024].

## Đi tiếp từ đây

Chương 12 đếm các tập không chứa một mẫu cho trước bằng container. D8 Tổ hợp cộng tính dùng cận cho các tập mũ bên cạnh giải tích Fourier, và là nơi trình bày định lý Cauchy-Davenport trong @exr:capm-cauchy-davenport. D23 dùng các đa thức bằng 0 trên một tập điểm cho trước để chặn số liên thuộc.

## Sách khác

Zhao trình bày cận cho các tập mũ bằng hạng lát trong một chương về cấp số cộng [@zhao2023]. Jukna có các chương về phương pháp đa thức và về đại số tuyến tính trong tổ hợp [@jukna2011]. Sau chương này, bài báo gốc của Alon rất dễ đọc [@alon1999].

Mathlib có Nullstellensatz tổ hợp với tên `MvPolynomial.combinatorial_nullstellensatz_exists_eval_ne_zero`. Thư viện này có định lý Chevalley-Warning với tên `char_dvd_card_solutions` cho một đa thức, cùng một phiên bản cho nhiều đa thức [@mathlib2026]. Theo những gì chúng tôi tìm được, thư viện chưa có hạng lát, cũng chưa có cận cho các tập mũ. S. Dahmen, J. Hölzl và R. Lewis đã kiểm chứng cận của Ellenberg và Gijswijt bằng Lean năm 2019 [@dahmen2019].
