---
title: Ghi chú
source: content/N3-real-analysis/08-contractions/notes.md
source_hash: "92b52ca8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phương pháp của chương này có trước định lý của nó. Carl Gustav Jacob Jacobi đã giải các phương trình chuẩn của phương pháp bình phương tối thiểu bằng phép lặp vào năm 1845. Trước hết ông làm cho đường chéo lớn bằng một phép quay, rồi lần lượt giải mỗi phương trình theo ẩn trên đường chéo của nó [@jacobi1845]. Đây là phép lặp của @sec:cmap-linear. Émile Picard dùng các xấp xỉ liên tiếp vào năm 1890 để chứng minh sự tồn tại nghiệm của phương trình vi phân [@picard1890]. Ernst Lindelöf chỉ ra vào năm 1894 rằng các bước lặp hội tụ trên một đoạn dài hơn đoạn mà Picard đã tìm ra [@lindelof1894]. Ivar Fredholm giải các phương trình tích phân loại hai vào năm 1903, bằng giới hạn của các định thức của các hệ tuyến tính hữu hạn [@fredholm1903]. Phương pháp của ông dùng được cho mỗi $\lambda$ không phải là giá trị riêng, trong khi phép lặp của @sec:cmap-integral-equations cần $|\lambda|$ nhỏ.

Stefan Banach phát biểu nguyên lý ánh xạ co trong luận án năm 1922 của ông, như Định lý 6, cho các không gian định chuẩn đầy đủ, và áp dụng nó cho các phương trình tích phân [@banach1922]. Chứng minh chỉ cần mêtric, và vào năm 1930 Renato Caccioppoli đã tìm ra dạng cho các không gian mêtric đầy đủ, độc lập với Banach [@caccioppoli1930]. Nhiều tác giả gọi kết quả này là định lý Banach-Caccioppoli. Jacek Jachymski, Izabela Jóźwik và Małgorzata Terepeta kể lại câu chuyện này trong bài tổng quan của họ nhân dịp một trăm năm của định lý [@jachymski2024]. Adam Bielecki đưa ra chuẩn có trọng của @def:cmap-weighted-norm vào năm 1956. Với chuẩn đó, toán tử Picard là một ánh xạ co trên toàn bộ đoạn [@bielecki1956]. Thomas Grönwall chứng minh bất đẳng thức của ông trong @sec:cmap-parameters vào năm 1919, trong một bài báo về sự phụ thuộc của nghiệm vào một tham số [@gronwall1919].

Felix Hausdorff định nghĩa khoảng cách giữa các tập trong cuốn sách năm 1914 của ông [@hausdorff1914]. John Hutchinson kết hợp nó với nguyên lý ánh xạ co vào năm 1981. Ông chứng minh @thm:cmap-hutchinson và tính số chiều của các tập tự đồng dạng của @exr:cmap-self-similar [@hutchinson1981]. Michael Barnsley và Stephen Demko đặt tên cho các hệ hàm lặp vào năm 1985, và vẽ các tập hút của chúng bằng phép lặp ngẫu nhiên [@barnsleydemko1985]. Cuốn sách của Barnsley làm cho trò chơi hỗn loạn và cây dương xỉ được biết đến rộng rãi [@barnsley1993].

Michael Edelstein chứng minh @prop:cmap-edelstein vào năm 1962 [@edelstein1962]. Định lý điểm bất động Brouwer có trước định lý của Banach. Theo bài tổng quan ở trên, Luitzen Brouwer chứng minh nó cho hình cầu trong $\mathbb{R}^3$ vào năm 1909, và Jacques Hadamard cho mọi số chiều một năm sau đó [@jachymski2024]. Sau đó Brouwer đưa ra một chứng minh cho mọi số chiều bằng bậc của ánh xạ [@brouwer1911]. Các chứng minh này không cho cách tìm điểm bất động, trong khi nguyên lý ánh xạ co tính ra nó.

## Đi tiếp từ đây

N4, Chương 3 nhắc lại chương này cho các dòng của phương trình vi phân và cho sự phụ thuộc của nghiệm vào dữ liệu. Chương 11 chứng minh định lý hàm ngược trong không gian Banach bằng một ánh xạ co, như N2 đã làm trong $\mathbb{R}^n$, và dùng @cor:cmap-invertible-open. C1 dùng nguyên lý ánh xạ co cho phép lặp điểm bất động, và C3 dùng nó cho các phương pháp lặp giải hệ tuyến tính. N7 xét các phương trình tích phân với nhân compact, nơi lý thuyết Fredholm đúng với mỗi $\lambda$, và chứng minh định lý điểm bất động Schauder. G1 chứng minh định lý Brouwer bằng bậc, và trình bày các ứng dụng của nó trong tôpô.

## Sách khác

[@rudin1976, Chapter 9] chứng minh nguyên lý ánh xạ co cho các không gian mêtric đầy đủ, và dùng nó cho định lý hàm ngược. [@pugh2015, Chapter 4] chứng minh nguyên lý ánh xạ co trong không gian các hàm liên tục, và áp dụng nó cho phương trình vi phân. [@tao2016b, Chapter 6] chứng minh nguyên lý ánh xạ co và dùng nó cho định lý hàm ngược trong $\mathbb{R}^n$. [@searcoid2006] chứng minh định lý Banach trong không gian mêtric, kèm các ví dụ. [@barnsley1993] trình bày chi tiết khoảng cách Hausdorff và các hệ hàm lặp, với nhiều hình vẽ. Mathlib gọi một ánh xạ co là `ContractingWith`, với điểm bất động `ContractingWith.fixedPoint`. Các tính chất của nó là `ContractingWith.fixedPoint_isFixedPt`, `ContractingWith.fixedPoint_unique` và `ContractingWith.tendsto_iterate_fixedPoint`. Các cận của @thm:cmap-banach và @prop:cmap-a-posteriori là `ContractingWith.apriori_dist_iterate_fixedPoint_le` và `ContractingWith.dist_fixedPoint_le`. Chuỗi Neumann là `NormedRing.inverse_one_sub`, với `summable_geometric_of_norm_lt_one` và `mul_neg_geom_series`. Các giả thiết của định lý Picard-Lindelöf tạo thành cấu trúc `IsPicardLindelof`. Khoảng cách Hausdorff là `Metric.hausdorffDist`, và không gian các tập compact không rỗng là `TopologicalSpace.NonemptyCompacts`, đầy đủ theo `EMetric.NonemptyCompacts.completeSpace` [@mathlib2026].
