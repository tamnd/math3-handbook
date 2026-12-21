---
title: Ghi chú
source: content/G5-algebraic-topology/07-exact-sequences-excision/notes.md
source_hash: "56027ed7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1887, Jordan phát biểu rằng một đường cong đóng trong mặt phẳng không tự cắt chia mặt phẳng thành hai phần [@jordan1887]. Chứng minh của ông xử lý các đa giác cẩn thận còn trường hợp tổng quát thì kém hơn, và năm 1905 Veblen đưa ra chứng minh đầu tiên được chấp nhận là đầy đủ [@veblen1905]. Brouwer chứng minh các định lý của Mục 7.4 và Mục 7.6 vào các năm 1911 và 1912, bằng bậc của ánh xạ và xấp xỉ đơn hình, và không dùng nhóm đồng điều nào. Ông chứng minh rằng $\mathbb{R}^m$ và $\mathbb{R}^n$ không đồng phôi khi $m \ne n$ [@brouwer1911b], định lý tách ở mọi số chiều [@brouwer1911c], và định lý bất biến miền [@brouwer1912]. Năm 1922, Alexander chứng minh lại định lý tách bằng đồng điều [@alexander1922]. Ông tính đồng điều của phần bù của một tập trong một mặt cầu từ chính tập đó, bằng phương pháp của @prop:exc-complements, và điều này trở thành đối ngẫu Alexander.

Năm 1929, Mayer tìm ra hệ thức giữa các số Betti của hai phức, của hợp của chúng và của giao của chúng [@mayer1929]. Năm 1930, Vietoris phát biểu nó cho các nhóm đồng điều [@vietoris1930]. Cả hai đều viết các đẳng thức giữa các con số và các nhóm, chứ không phải một dãy khớp. Dãy khớp dài của một cặp xuất hiện trong những năm 1940, và năm 1947 Kelley và Pitcher gọi các dãy như vậy là khớp. Sau đó, năm 1952, Eilenberg và Steenrod lấy tính bất biến đồng luân, dãy khớp của một cặp và định lý cắt bỏ làm tiên đề [@eilenbergsteenrod1952]. Họ chứng minh rằng các tiên đề này, cùng với đồng điều của một điểm, xác định đồng điều của mỗi phức hữu hạn (@exr:exc-eilenberg-steenrod). Năm 1966, McCord chứng minh rằng các không gian hữu hạn có đồng điều của các khối đa diện [@mccord1966].

## Đi tiếp từ đây

Chương 8 dùng các cặp $(X^k, X^{k-1})$ gồm các khung của một phức CW, như trong chứng minh của @thm:shom-simplicial-singular, để dựng đồng điều ô. Chương này cũng định nghĩa bậc của một ánh xạ $S^n \to S^n$ bằng phần tử sinh của Mục 7.4. Chương 9 đối ngẫu hóa các dãy khớp dài, định lý cắt bỏ và dãy Mayer-Vietoris sang đối đồng điều. Chương 11 dùng đồng điều địa phương để định nghĩa định hướng của đa tạp, và chứng minh đối ngẫu Poincaré bằng dãy Mayer-Vietoris, với quy nạp trên các tập mở. G4 Mục 1.2 dùng @cor:exc-invariance-dimension, G4 Mục 1.7 dùng @cor:exc-boundary, và G4 Mục 2.6 dùng @thm:exc-invariance-domain. N3 Chương 6 đã hứa tính bất biến của số chiều, và @cor:exc-invariance-dimension chứng minh nó.

Trong Mathlib [@mathlib2026], đồng cấu nối của một dãy khớp ngắn các phức là `ShortComplex.ShortExact.δ`, và tính khớp của dãy dài là `HomologicalComplex.HomologySequence` với `homology_exact₁`, `homology_exact₂` và `homology_exact₃`. Bổ đề năm là `CategoryTheory.Abelian.isIso_of_epi_of_isIso_of_isIso_of_mono`, và bổ đề con rắn là `ShortComplex.SnakeInput.snake_lemma`. Các tiên đề của Eilenberg và Steenrod là `TopPair.HomologyPretheory` và `IsEilenbergSteenrod`. Định lý cắt bỏ cho đồng điều kỳ dị, đồng điều của các mặt cầu, dãy Mayer-Vietoris, định lý Jordan-Brouwer và định lý bất biến miền chưa có trong Mathlib.

## Sách khác

Hatcher [@hatcher2002, Section 2.1 and Section 2.2] chứng minh định lý cắt bỏ bằng phép chia trọng tâm theo cùng cách, và vẽ nhiều biểu đồ dãy khớp. Mục 2.B của ông chứng minh định lý Jordan-Brouwer và định lý bất biến miền bằng @prop:exc-complements. Massey [@massey1991] phát triển dãy Mayer-Vietoris trước và suy ra nhiều phép tính từ nó. Eilenberg và Steenrod [@eilenbergsteenrod1952] vẫn là nguồn cho các tiên đề và cho vai trò của các dãy khớp.
