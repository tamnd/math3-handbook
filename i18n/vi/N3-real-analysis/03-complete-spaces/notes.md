---
title: Ghi chú
source: content/N3-real-analysis/03-complete-spaces/notes.md
source_hash: "96a6a1cd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Điều kiện trên các số hạng của một dãy có trước các không gian mêtric. Augustin-Louis Cauchy phát biểu nó trong giáo trình năm 1821 của ông [@cauchy1821], cho các tổng riêng của một chuỗi: chuỗi hội tụ khi tổng của các khối số hạng của nó trở nên nhỏ tùy ý. Ông coi điều này là hiển nhiên. Không có một định nghĩa của các số thực, ông không thể chứng minh rằng một dãy như vậy có giới hạn, và lỗ hổng này là điều mà các phép dựng của năm mươi năm sau đó lấp đầy.

Charles Méray lấp nó trước tiên, trong một bài báo năm 1869 [@meray1869]. Ông lấy các dãy số hữu tỉ thỏa mãn điều kiện của Cauchy làm các số mới, và gọi hai dãy là bằng nhau khi hiệu của chúng dần tới $0$. Georg Cantor đưa ra cùng phép dựng đó năm 1872, trong bài báo về chuỗi lượng giác cũng đã đặt tên cho các điểm giới hạn [@cantor1872]. Cantor gọi các dãy này là các dãy cơ bản. Ông cũng lập các dãy cơ bản của các số mới, và nhận xét rằng chúng không cho gì mới, nên quá trình dừng lại sau một bước, như trong @sec:cmpl-reals-padics. Cùng năm đó, Richard Dedekind thay vào đó dựng các số thực từ các lát cắt [@dedekind1872], và N1 theo phương pháp của ông.

Felix Hausdorff chuyển phép dựng từ các số sang các không gian trong cuốn sách năm 1914 của ông [@hausdorff1914]. Ông gọi một không gian mêtric là đầy đủ khi mỗi dãy cơ bản của nó hội tụ, và dựng bổ sung đầy đủ của một không gian mêtric từ các lớp của các dãy này, bằng phương pháp của @sec:cmpl-completion. Stefan Banach lấy các không gian định chuẩn đầy đủ làm khung cho luận án năm 1922 của ông [@banach1922], trong đó ông cũng chứng minh định lý về các ánh xạ co của Chương 8. Năm 1935, Kazimierz Kuratowski đặt mỗi không gian mêtric, bằng một phép đẳng cự, vào bên trong không gian các hàm bị chặn của nó [@kuratowski1935]. Điều này cho bổ sung đầy đủ mà không cần các lớp dãy, như trong @exr:cmpl-kuratowski-embedding.

Các số $p$-adic đến từ lý thuyết số chứ không phải từ giải tích. Kurt Hensel đưa ra chúng năm 1897 [@hensel1897], dưới dạng các khai triển của các số theo lũy thừa của một số nguyên tố, tương tự như chuỗi lũy thừa của một hàm quanh một điểm. Ông tìm nghiệm của các đa thức trong chúng theo từng chữ số, bằng phương pháp của @alg:cmpl-hensel. Cách nhìn $\mathbb{Q}_p$ như bổ sung đầy đủ của $\mathbb{Q}$ đối với khoảng cách $p$-adic đến sau, và ngày nay nó là định nghĩa đầu tiên thông dụng [@gouvea1997].

## Đi tiếp từ đây

Chương 4 chứng minh rằng một không gian mêtric là compact khi và chỉ khi nó đầy đủ và mỗi $\varepsilon$ cho một phủ hữu hạn bởi các $\varepsilon$-hình cầu, nên tính đầy đủ là một nửa của tính compact. Chương 7 gọi một không gian định chuẩn đầy đủ là một không gian Banach, và tìm thấy các không gian $\ell^1$, $\ell^2$, $\ell^\infty$ và $C[a, b]$ của chương này trong số đó. Chương 8 chứng minh rằng một ánh xạ co của một không gian mêtric đầy đủ có đúng một điểm bất động, và dùng nó cho các phương trình và phương trình vi phân. Chương 9 chứng minh định lý Baire cho các không gian mêtric đầy đủ, với các hình cầu lồng nhau của @thm:cmpl-cantor-intersection. Chương 13 quay lại @prop:cmpl-l1-incomplete với các hàm bậc thang, và phát biểu rằng không gian $L^1$ của tích phân Lebesgue là bổ sung đầy đủ của chúng. Các số $p$-adic quay lại ở kệ T, trong các tập về trường số và về trường địa phương, nơi phương pháp của Hensel là một công cụ đầu tiên.

## Sách khác

[@rudin1976, Chapter 3] định nghĩa các không gian mêtric đầy đủ bằng các dãy Cauchy, và để bổ sung đầy đủ cho một bài tập. [@pugh2015, Chapter 2] dựng bổ sung đầy đủ bằng các lớp dãy Cauchy, và cả bằng phép nhúng vào các hàm bị chặn. [@tao2016b, Chapter 1] chứng minh cẩn thận các kết quả về không gian con đầy đủ và xét bổ sung đầy đủ trong các bài tập. [@searcoid2006] dành cả một chương cho tính đầy đủ, với nhiều ví dụ về không gian đầy đủ và không đầy đủ. [@gouvea1997] dựng $\mathbb{Q}_p$ như một bổ sung đầy đủ và chứng minh bổ đề Hensel, ở một mức độ gần với chương này. [@koblitz1984, Chapter 1] đi qua cùng nội dung nhanh hơn và tiếp tục sang giải tích $p$-adic. Mathlib phát biểu tính đầy đủ bằng `CauchySeq`, `CompleteSpace` và `IsComplete`, dựng bổ sung đầy đủ là `UniformSpace.Completion`, và định nghĩa `Padic` là bổ sung đầy đủ của các số hữu tỉ đối với chuẩn $p$-adic, với `PadicInt` cho các số nguyên $p$-adic [@mathlib2026].
