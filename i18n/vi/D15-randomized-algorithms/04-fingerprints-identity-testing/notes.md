---
title: "Ghi chú"
source: content/D15-randomized-algorithms/04-fingerprints-identity-testing/notes.md
source_hash: "f941e8ca"
translator: agent
reviewed_by: ""
---

## Lịch sử

Freivalds mô tả các thuật toán có đồng xu nhanh hơn các thuật toán đã biết không có đồng xu, và một trong số đó kiểm tra một tích của các ma trận [@freivalds1979]. Karp và Rabin dùng các dấu vân tay chọn ngẫu nhiên để tìm một mẫu trong một văn bản [@karp1987]; D12, Chương 10 trình bày thuật toán của họ. Ý tưởng kiểm tra một đa thức bằng giá trị của nó tại một điểm ngẫu nhiên xuất hiện trong các bài báo của DeMillo và Lipton [@demillolipton1978], Zippel [@zippel1979] và Schwartz [@schwartz1980]. D3, Chương 10 chứng minh bổ đề mang tên họ.

Với các cặp ghép, chúng tôi theo phần lịch sử trong bài báo của Mulmuley, Vazirani và Vazirani [@mulmuley1987]. Bài báo xuất hiện lần đầu, với cùng nhan đề, trong kỷ yếu của STOC 1987. Phần lịch sử đó ghi công Edmonds về một phép khử tính định thức của một ma trận nguyên với số phép toán bit là đa thức. Edmonds cũng hỏi làm thế nào để quyết định nhanh một ma trận các biến có khả nghịch không, và ma trận của @def:fing-edmonds-matrix mang tên ông. Lovász đề xuất đặt các số ngẫu nhiên vào ma trận Tutte, và ông chứng minh rằng hạng của nó gấp đôi cỡ của một cặp ghép lớn nhất [@lovasz1979]. Chúng tôi không có bài báo của Lovász, và chúng tôi nêu nội dung của nó theo cách phần lịch sử của [@mulmuley1987] và danh sách nguồn của chúng tôi nêu. Rabin và Vazirani tìm một cặp ghép hoàn hảo bằng cách nghịch đảo khoảng $n/2$ ma trận, lần lượt từng ma trận một [@rabinvazirani1989].

Tìm một cặp ghép bằng cách song song khó hơn quyết định có cặp ghép hay không. Theo cùng phần lịch sử đó, Karp, Upfal và Wigderson cho thuật toán RNC đầu tiên cho phép tìm kiếm này [@karpupfalwigderson1986]. Sau đó Mulmuley, Vazirani và Vazirani cho bổ đề cô lập và thuật toán đơn giản hơn của @sec:fing-mvv, với thuật toán của Pan cho định thức và ma trận phụ hợp. Họ cũng nhận xét rằng bổ đề cho một chứng minh ngắn của định lý của Valiant và Vazirani [@valiantvazirani1986]: tính thỏa được quy dẫn, bằng một phép quy dẫn ngẫu nhiên hóa, về các công thức có nhiều nhất một phép gán thỏa mãn. Theo cùng phần lịch sử đó, phép kiểm tra của Lovász đã chạy được song song, vì Csanky đã đưa định thức vào NC [@csanky1976].

Kabanets và Impagliazzo liên hệ việc bỏ các bit ngẫu nhiên khỏi phép kiểm tra đồng nhất thức với các cận dưới cho mạch [@kabanetsimpagliazzo2004]. Phép thử nguyên tố của Agrawal, Kayal và Saxena [@agrawal2004] cho phép kiểm tra của @sec:fing-pit kiểm tra số nguyên tố của nó mà không cần đồng xu. Cận của @lem:fing-many-primes là một dạng yếu của các cận của Chebyshev, mà T1 Lý thuyết số sơ cấp chứng minh trong Chương 10 của nó.

## Đi tiếp từ đây

Chương 3 ánh xạ các khóa dài tới các giá trị ngắn bằng một hàm ngẫu nhiên, để hai khóa khác nhau hiếm khi xung đột. Đây lại là ý tưởng của dấu vân tay. Chương 11 lấy mẫu các cặp ghép bằng một xích Markov, và Chương 12 xấp xỉ vĩnh thức. Vĩnh thức của ma trận $0$-$1$ của một đồ thị hai phía là @eq:det-formula không có các dấu, nên nó đếm các cặp ghép hoàn hảo, và không có số hạng nào triệt tiêu nhau như trong @pit:fing-all-ones. D14 Độ phức tạp tính toán đặt các phép kiểm tra của chương này vào các lớp RP và coRP trong Chương 5 của nó, và Chương 6 của nó trình bày các mạch và lớp NC.

## Sách khác

Motwani và Raghavan [@motwaniraghavan1995] trình bày dấu vân tay, phép kiểm tra Freivalds, phép kiểm tra các đồng nhất thức đa thức và các cặp ghép hoàn hảo trong Chương 7, và tìm các cặp ghép hoàn hảo song song bằng bổ đề cô lập trong Chương 12. Mitzenmacher và Upfal [@mitzenmacherupfal2017] mở đầu Chương 1 của họ bằng phép kiểm tra các đồng nhất thức đa thức và phép kiểm tra Freivalds. Tài liệu của Roughgarden [@roughgarden2016] nói về các giao thức tất định và ngẫu nhiên hóa và các cận dưới của chúng, viết cho những người thiết kế thuật toán.

Mathlib có định thức, `Matrix.det`, và định thức của ma trận Vandermonde, `Matrix.det_vandermonde`. Nó có bổ đề Schwartz-Zippel dưới hai dạng, `MvPolynomial.schwartz_zippel_totalDegree` với bậc toàn phần và `MvPolynomial.schwartz_zippel_sum_degreeOf` với các bậc theo từng biến [@mathlib2026]. Tích vô hướng của các vectơ là `dotProduct`, viết là `⬝ᵥ`. Tại commit mà cuốn sách này dùng, Mathlib không có mạch số học, không có ma trận Edmonds và không có bổ đề cô lập. @exr:fing-lean chứng minh phép đếm đứng sau @thm:fing-freivalds.
