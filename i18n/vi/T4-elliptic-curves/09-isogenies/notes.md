---
title: Ghi chú
source: content/T4-elliptic-curves/09-isogenies/notes.md
source_hash: "fc45e174"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hasse chứng minh chặn của ông vào năm 1936 thông qua vành các tự đồng cấu của đường cong [@hasse1936]. Mục 9.4 là phương pháp của ông trong trang phục hiện đại. Deuring phân loại các vành tự đồng cấu vào năm 1941 [@deuring1941].

Weil định nghĩa cặp ghép của ông vào những năm 1940, như một phần trong chứng minh giả thuyết Riemann cho các đường cong trên trường hữu hạn. Thuật toán Miller có từ năm 1986 và được công bố năm 2004 [@miller2004]. Vélu công bố các công thức của ông trong một ghi chú ngắn năm 1971 [@velu1971]. Năm 1966, Tate chứng minh rằng trên $\mathbb{F}_q$, các đẳng giống, sau khi tenxơ với $\mathbb{Z}_\ell$, chính là các ánh xạ giữa các môđun Tate giao hoán với Frobenius [@tate1966]. Vậy hai đường cong trên $\mathbb{F}_q$ đẳng giống với nhau trên $\mathbb{F}_q$ khi và chỉ khi chúng có cùng số điểm, đây là chiều đảo của @exr:isog-isogenous-count.

## Sách khác

[@silverman2009, Chapter III] trình bày nội dung của chương này sâu hơn. Sách có các chứng minh mà ta trích dẫn. [@washington2008, Chapters 11 and 12] tính cặp ghép Weil và các công thức Vélu với nhiều ví dụ.

## Liên kết

Chương 4 dùng đẳng giống bậc 2 của @prop:mord-two-isogeny cho định lý Mordell yếu (@thm:mord-weak). Chương 6 tạm thừa nhận các sự kiện của @prop:ecff-degree để chứng minh chặn Hasse. Mục 9.4 chứng minh chúng từ các sự kiện được trích dẫn về đẳng giống đối ngẫu và về $c_\phi$. A5, Chương 12, đã định nghĩa tôpô Krull và đặc trưng chia đường tròn được dùng trong @prop:isog-galois-gl2. A6, Chương 1, cho vành tự đồng cấu của một môđun được dùng trong mục cuối.

## Đi tiếp từ đây

Chương 10 nghiên cứu các đường cong có vành tự đồng cấu là một vành bậc hai ảo, tức là các đường cong có phép nhân phức. Định lý ảnh mở của Serre nói rằng với một đường cong trên $\mathbb{Q}$ không có phép nhân phức, $\rho_\ell$ là toàn ánh với mọi $\ell$ trừ hữu hạn giá trị. Công thức $\#E(\mathbb{F}_q) = \det(I - \varphi_\ell)$ là hình mẫu cho các giả thuyết Weil về các đa tạp trên trường hữu hạn [@weil1949], với đối đồng điều étale thay cho môđun Tate. T10 chứng minh định lý đẳng giống của Tate cho các đa tạp Jacobi trên trường hữu hạn, và T12 nghiên cứu các biểu diễn $\rho_\ell$ trong trường hợp tổng quát. Các đồ thị như những đồ thị của Mục 9.3, dựng trên các đường cong siêu kỳ dị, là nền tảng của mật mã dựa trên đẳng giống, mà C9 trình bày bên cạnh các sơ đồ dựa trên cặp ghép.
