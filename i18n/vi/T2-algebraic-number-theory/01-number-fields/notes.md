---
title: "Ghi chú"
source: content/T2-algebraic-number-theory/01-number-fields/notes.md
source_hash: "b5a430a4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1831 Gauss giới thiệu hồi ký thứ hai của ông về các thặng dư trùng phương, làm việc với các số $a + bi$ thay cho các số nguyên hữu tỉ, và ông vẽ chúng thành các điểm của mặt phẳng [@gauss1831]. Kummer nghiên cứu các số nguyên được dựng từ một căn của đơn vị có cấp nguyên tố. Ở những chỗ thiếu các nhân tử nguyên tố, ông thêm vào các nhân tử lý tưởng, và ông chứng minh rằng phân tích thành chúng là duy nhất [@kummer1847].

Dedekind cho định nghĩa mà chương này dùng. Năm 1871 ông định nghĩa các số nguyên của một trường các số đại số là các nghiệm của các đa thức monic có hệ số nguyên, trong một phụ lục cho các bài giảng của Dirichlet [@dedekind1871]. Hồi ký năm 1877 của ông giải thích lý thuyết một cách chi tiết [@dedekind1877], và Stillwell đã dịch nó sang tiếng Anh [@dedekind1996]. Nó cho thấy với các số $a + b\sqrt{-5}$ vì sao phân tích duy nhất không đúng. Bản báo cáo năm 1897 của Hilbert sắp xếp lại lý thuyết của Kummer, Dedekind và Kronecker [@hilbert1897].

Bài báo năm 1857 của Kronecker có hai định lý về các phương trình monic có hệ số nguyên [@kronecker1857]. Theo định lý thứ nhất, các nghiệm là căn của đơn vị nếu tất cả chúng có giá trị tuyệt đối $1$, và @thm:nfld-kronecker bắt nguồn từ đó. Định lý thứ hai gần với @exr:nfld-two-cos. Schinzel và Zassenhaus làm mạnh cả hai định lý vào năm 1965 [@schinzelzassenhaus1965]. Họ phỏng đoán rằng một số nguyên khác không bậc $n$ không phải là căn của đơn vị có nhà ít nhất là $1 + c/n$, với một hằng số $c > 0$. Dimitrov đã chứng minh điều này vào năm 2019 [@dimitrov2019].

## Đi tiếp từ đây

T1 đã làm việc trong $\mathbb{Z}[i]$ và $\mathbb{Z}[\sqrt{-2}]$, và đã gặp hai cách phân tích của $6$ trong $\mathbb{Z}[\sqrt{-5}]$ (T1, @exr:sqs-sqrt-minus-5). Theo @ex:nfld-quadratic cả ba đều là các vành số nguyên, nên thất bại ở vành cuối không được sửa bằng cách thêm số. Chương 2 tính $\mathcal{O}_K$ bằng biệt thức. Chương 3 khôi phục phân tích duy nhất bằng các iđêan. Chương 5 biến bức tranh của @fig:nfld-real-dense thành hình học của các số, và Chương 7 tìm mọi phần tử khả nghịch của $\mathcal{O}_K$, với $\mu_K$ là phần hữu hạn.

Trong Mathlib [@mathlib2026] một trường số là lớp `NumberField`, và $\mathcal{O}_K$ là `NumberField.RingOfIntegers`. @prop:nfld-minimal-polynomial suy ra từ `minpoly.isIntegrallyClosed_eq_field_fractions'`. Số các phép nhúng là `NumberField.Embeddings.card`. Thư viện đếm các phép nhúng thực và các cặp phức như các vị trí vô hạn, bằng `NumberField.InfinitePlace.nrRealPlaces` và `NumberField.InfinitePlace.nrComplexPlaces`. @thm:nfld-integral-basis là `NumberField.RingOfIntegers.basis`, với hạng trong `NumberField.RingOfIntegers.rank`, và `NumberField.integralBasis` là cùng cơ sở đó trên $\mathbb{Q}$. @thm:nfld-bounded là `NumberField.Embeddings.finite_of_norm_le`, được phát biểu cho các số nguyên của một trường. @thm:nfld-kronecker là `NumberField.Embeddings.pow_eq_one_of_norm_le_one`. Nhà là `NumberField.house`, còn $\mu_K$ và $w_K$ là `NumberField.Units.torsion` và `NumberField.Units.torsionOrder`.

## Sách khác

[@marcus2018, Chapter 2] trình bày các trường số và các vành số, với nhiều bài tập. [@stewarttall2015] bắt đầu từ các số đại số và xét sớm các trường bậc hai và các trường chia đường tròn. [@neukirch1999, Chapter I] ngắn hơn và tổng quát hơn, và đi đến các iđêan sau vài trang.
