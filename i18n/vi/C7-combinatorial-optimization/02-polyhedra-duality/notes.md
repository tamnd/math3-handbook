---
title: "Ghi chú"
source: content/C7-combinatorial-optimization/02-polyhedra-duality/notes.md
source_hash: "e766eb83"
translator: agent
reviewed_by: ""
---

## Lịch sử

Minkowski nghiên cứu các vật thể lồi bằng các bất đẳng thức tuyến tính trong cuốn sách năm 1896 của ông [@minkowski1896]. Năm 1902, Farkas chứng minh rằng một bất đẳng thức tuyến tính thuần nhất suy ra được từ các bất đẳng thức khác khi và chỉ khi nó là một tổ hợp không âm của chúng [@farkas1902]. Năm 1935, Weyl chỉ ra rằng một nón có hữu hạn phần tử sinh được xác định bởi hữu hạn bất đẳng thức tuyến tính, và ngược lại [@weyl1935]. Hermite đưa các ma trận nguyên về một dạng tam giác năm 1851 [@hermite1851], và dạng của @exr:pldy-hermite mang tên ông.

Edmonds mô tả đa diện của một matroid năm 1971 [@edmonds1971]. Năm 1974, Hoffman đưa ra một định lý tổng quát kiểu “luồng lớn nhất, lát cắt nhỏ nhất” [@hoffman1974]. Năm 1977, Edmonds và Giles chứng minh một hệ thức min-max với các nghiệm tối ưu nguyên cho một lớp lớn các bài toán quy hoạch tuyến tính [@edmondsgiles1977]. Hai định lý của Mục 2.6 và Mục 2.7 có trong cuốn sách của Schrijver [@schrijver1986, Chapter 22].

Năm 1979, Khachiyan dùng phương pháp ellipsoid để chỉ ra rằng các bài toán quy hoạch tuyến tính với dữ liệu nguyên giải được trong thời gian đa thức [@khachiyan1979]. Năm 1981, Grötschel, Lovász và Schrijver nhận ra điều này có ý nghĩa gì với các bài toán tổ hợp [@grotschellovaszschrijver1981], và cuốn sách năm 1988 của họ có lý thuyết đầy đủ [@grotschellovaszschrijver1988].

## Đi tiếp từ đây

Chương 3 áp dụng chương này cho đường đi và cây, còn Chương 6 áp dụng nó cho cặp ghép. Chương 7 nghiên cứu các ma trận $A$ mà $Ax \le b$ cho một tập đa diện nguyên với *mỗi* $b$ nguyên, và các cách tổng quát để tìm những bất đẳng thức mới. Chương 6 và Chương 8 chứng minh tính nguyên đối ngẫu hoàn toàn cho cặp ghép và matroid, và Chương 9 đi tiếp đến các hàm dưới môđun (submodular). Tập C33 Quy hoạch nguyên trình bày các mặt phẳng cắt và bao nguyên một cách tổng quát.

Số bước của phương pháp ellipsoid phụ thuộc vào kích thước của các số trong dữ liệu. Trong một thuật toán đa thức mạnh (@def:gopt-strongly-polynomial), số bước bị chặn bởi một đa thức chỉ theo $m$ và $n$. Chưa có bài báo đã qua bình duyệt nào cho một thuật toán đa thức mạnh để giải các bài toán quy hoạch tuyến tính. Một bản thảo ngày 24 tháng 11 năm 2026 tuyên bố có một thuật toán như thế [@openai2026stronglp]. Trang của bản thảo cũng thông báo có một chứng minh trong Lean cho dữ liệu hữu tỉ, mà chúng tôi chưa kiểm tra. Chúng tôi xem trang này ngày 27 tháng 12 năm 2026. Tuyên bố đó chưa được bình duyệt, và không phần nào của tập sách này dùng đến nó.

## Sách khác

Cuốn sách của Schrijver [@schrijver1986] là nguồn chuẩn cho chương này: các Chương 7 và 8 về Farkas và các mặt, 13 và 14 về phương pháp ellipsoid và bài toán tách, 22 về tính nguyên đối ngẫu hoàn toàn. Korte và Vygen [@kortevygen2018, Chapters 3 to 5] trình bày cùng nội dung với sự chú ý đến các thuật toán tổ hợp. Bertsimas và Tsitsiklis [@bertsimas1997] là một cuốn nhập môn về quy hoạch tuyến tính với nhịp độ chậm hơn.

Trong Mathlib [@mathlib2026], `IsExposed` là khái niệm về một mặt được xác định bởi một hàm tuyến tính liên tục, và `exposedPoints_subset_extremePoints` nói rằng một điểm lộ (exposed point) là điểm cực biên. `Set.extremePoints` là tập các góc. Bổ đề Farkas có ở đó dưới dạng `ProperCone.hyperplane_separation`, cho các nón lồi đóng.
