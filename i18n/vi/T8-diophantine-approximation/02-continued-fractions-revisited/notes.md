---
title: "Ghi chú"
source: content/T8-diophantine-approximation/02-continued-fractions-revisited/notes.md
source_hash: "6a8ef1bf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euler đưa ra các thương riêng của $e$ [@euler1744]. Các tích phân trong @sec:dcfr-e bắt nguồn từ Hermite, và chứng minh của ta theo Cohn [@cohn2006]. Padé sắp xếp các xấp xỉ của một chuỗi lũy thừa thành một bảng [@pade1892]. Định lý về phần đuôi chung lấy từ sách giáo khoa về đại số cao cấp của Serret [@panti2018].

Markov tìm ra các số trong @thm:dcfr-markov bằng các dạng toàn phương [@markov1879; @markov1880]. Hurwitz chứng minh cận $\sqrt5$ cho các phân số [@hurwitz1891]. Steinhaus nêu định lý về ba khoảng cách dưới dạng một giả thuyết, và Sós, Surányi và Świerczkowski chứng minh nó vào năm 1958 [@sos1958; @suranyi1958; @swierczkowski1958].

Zaremba gặp giả thuyết của mình khi tính các tích phân [@zaremba1972]. Bài báo của Hall ra đời sớm hơn [@hall1947]. Sau định lý cho hầu hết $q$ [@bourgainkontorovich2014], một bản thảo năm 2026 tuyên bố có một cận tuyệt đối cho mọi $q$ nguyên tố [@shkredov2026]. Bản thảo này chưa được phản biện.

## Đi tiếp từ đây

Chương 3 xuất phát từ số mũ của $e$ và chứng minh rằng $e$ siêu việt. Chương 10 dùng các xấp xỉ Padé của $(1 - z)^{1/3}$. Chương 11 hỏi tập các số có một số mũ cho trước lớn đến mức nào. Với hầu mọi số, N16 bàn về các thương riêng trong Chương 6 của quyển đó.

Trong Mathlib [@mathlib2026], các phân số hội tụ có tên `Real.convergent`. Tiêu chuẩn Legendre có tên `Real.exists_rat_eq_convergent`, và định lý Hurwitz có tên `Real.infinite_rat_abs_sub_lt_one_div_sqrt_five_mul_den_sq_of_irrational`. Vị từ `LiouvilleWith` mô tả phép xấp xỉ với một lũy thừa cho trước.

## Sách khác

Tài liệu [@cassels1957] là một cuốn sách ngắn kinh điển, có chứng minh của định lý Markov về phổ. Tài liệu [@bugeaud2004, Chapter 1] trình bày các số mũ và định lý Khinchin về xấp xỉ. Tài liệu [@aigner2013] kể câu chuyện về các số Markov, kèm các chứng minh.
