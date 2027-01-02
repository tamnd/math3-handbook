---
title: "Ghi chú"
source: content/G27-dimension-and-continua/04-covering-dimension/notes.md
source_hash: "47673674"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1911, Lebesgue phát biểu rằng khối lập phương $I^n$ có các phủ đóng hữu hạn mà các phần tử có đường kính nhỏ tùy ý, và không có điểm nào nằm trong $n + 2$ phần tử [@lebesgue1911]. Ông cũng phát biểu rằng nó không có phủ nào như vậy mà các phần tử có đường kính nhỏ hơn $1$ và không có điểm nào nằm trong $n + 1$ phần tử. Phác thảo chứng minh của ông có một lỗ hổng. Brouwer lấp lỗ hổng đó năm 1913, và Lebesgue đưa ra chứng minh của riêng ông trong một bài báo sau đó [@engelking1978, notes to Section 1.1]. Trong cùng bài báo năm 1913, Brouwer định nghĩa hàm chiều đầu tiên, Dimensionsgrad quy nạp của một không gian mêtric compact [@brouwer1913], [@engelking1978, notes to Section 1.1].

Čech chính thức đưa ra chiều phủ $\dim$ của các không gian chuẩn tắc năm 1933 [@cech1933]. Engelking ghi công cho bài báo này các phủ co đóng của các phủ hữu hạn, cận cho các không gian con đóng và định lý tổng đếm được [@engelking1978, notes to Sections 1.6 and 3.1]. Định lý $\dim \beta X = \dim X$ là của Wallman [@wallman1938], [@engelking1978, notes to Section 3.1]. Năm 1941, Hurewicz và Wallman viết một cuốn sách về chiều của các không gian mêtric khả li [@hurewicz1941].

Năm 1947, Dowker chứng minh định lý về phủ co cho các phủ hữu hạn địa phương và dạng của định lý này cho các không gian paracompact [@dowker1947]. Engelking ghi công cho Hemmingsen (1946) định lý về vách ngăn và định lý về tích cho các không gian compact. Định lý về việc mở rộng các ánh xạ vào mặt cầu được Hemmingsen, Alexandroff và Dowker tìm ra một cách độc lập, và với các không gian compact thì được Alexandroff và Morita tìm ra, cả hai đều vào năm 1940. Năm 1933, Kuratowski chứng minh các dạng cho không gian mêtric của các định lý về ánh xạ vào đa diện [@engelking1978, notes to Section 3.2]. Ostrand chứng minh định lý của ông về $n + 1$ họ các tập đôi một rời nhau năm 1965 cho các không gian khả mêtric, và năm 1971 cho các không gian chuẩn tắc [@ostrand1965], [@engelking1978, notes to Section 3.2].

## Đi tiếp từ đây

Chương về các không gian Euclid chứng minh $\dim [0, 1]^n = n$, tức là cận dưới mà Lebesgue đã phát biểu. Các chương sau của tập sách này so sánh $\dim$ với các chiều quy nạp, nhúng các compactum có chiều $n$ vào $\mathbb{R}^{2n+1}$ bằng các ε-ánh xạ, và đọc $\dim$ từ đối đồng điều qua @thm:covd-spheres.

Mathlib [@mathlib2026] không có chiều phủ. Tệp `Mathlib/Order/KrullDimension.lean` định nghĩa `Order.krullDim` của một tiền thứ tự, là cận trên đúng của độ dài các xích. Tệp `Mathlib/Topology/KrullDimension.lean` định nghĩa `topologicalKrullDim`, chiều Krull của các tập đóng bất khả quy, và chứng minh `topologicalKrullDim_subspace_le`. Chiều này hợp với tôpô Zariski. Trong một không gian Hausdorff, hai điểm có các lân cận mở rời nhau, nên mỗi tập đóng bất khả quy chỉ gồm một điểm, và một không gian Hausdorff khác rỗng có chiều Krull tôpô bằng $0$. Vậy chiều này không cho $\dim [0, 1] = 1$. Mathlib có các công cụ mà các chứng minh ở đây dùng: `PartitionOfUnity`, `ParacompactSpace`, `IsCompact.elim_finite_subcover` và `stoneCechExtend`.

## Sách khác

Engelking [@engelking1978, Chapter 3] chứng minh các định lý của chương này cho các không gian chuẩn tắc, cùng với nhiều định lý khác, và các ghi chú lịch sử của ông là nguồn của phần lớn các ghi công ở trên. Hurewicz và Wallman [@hurewicz1941] làm việc với các không gian mêtric khả li và định nghĩa chiều theo lối quy nạp. Trong bối cảnh đó, họ chứng minh định lý phủ, phép xấp xỉ bằng các đa diện và định lý về mặt cầu [@hurewicz1941, Theorems V 8, V 9 and VI 4].
