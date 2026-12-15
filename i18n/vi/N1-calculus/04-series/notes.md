---
title: Ghi chú
source: content/N1-calculus/04-series/notes.md
source_hash: "9e3c88ac"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tổng của vô hạn số hạng là một ý tưởng lâu đời. Archimedes tìm diện tích của một mảnh parabol bằng một chuỗi hình học với công bội $\tfrac14$, và ông lập luận bằng các tổng hữu hạn cùng một cận cho phần còn lại, tức là phương pháp của @prop:ser-tail. Nicole Oresme, ở Paris khoảng năm 1350, nghiên cứu các chuỗi vô hạn. Ông đưa ra cách nhóm của @prop:harmonic-diverges, với các khối 2, 4, 8 số hạng, mỗi khối có tổng ít nhất bằng $\tfrac12$ [@oconnor2003o]. Chứng minh này bị lãng quên, rồi được tìm lại vào thế kỷ mười bảy.

Ở thế kỷ mười tám, Euler và những người cùng thời tính toán với chuỗi một cách tự do. Euler tìm ra $\sum 1/n^2 = \pi^2/6$ năm 1734, và ông cũng viết tổng cho các chuỗi phân kỳ, chẳng hạn $1 - 1 + 1 - \cdots = \tfrac12$. Augustin-Louis Cauchy chấm dứt cách làm này trong cuốn Cours d'analyse năm 1821, viết cho sinh viên trường Bách khoa Paris (Ecole Polytechnique) [@bradley2009]. Ông định nghĩa tổng của một chuỗi là giới hạn của các tổng riêng của nó, và gọi một chuỗi không có giới hạn như vậy là chuỗi phân kỳ. Ông chứng minh tiêu chuẩn căn, tiêu chuẩn tỉ số, tiêu chuẩn cô đặc và định lý về tích của các chuỗi hội tụ tuyệt đối [@oconnor1997c]. Phần lớn các tiêu chuẩn của chương này là của ông. Tiêu chuẩn của @prop:ser-cauchy cũng có trong Cours, nhưng không có chứng minh đầy đủ; một chứng minh cần tính đầy đủ của số thực, điều chỉ được làm cho chính xác khoảng năm mươi năm sau.

Cách sắp xếp lại ở @sec:series-absolute làm tổng của chuỗi điều hòa đan dấu giảm một nửa là của Dirichlet năm 1837. Bernhard Riemann chứng minh @thm:riemann-rearrangement trong luận án Habilitation năm 1854 của ông về biểu diễn hàm số bằng chuỗi lượng giác; luận án được công bố sau khi ông mất [@oconnor1998r]. Franz Mertens chứng minh dạng mạnh hơn của định lý về tích năm 1875 [@mertens1875].

@exr:ser-primes, ở mức 4, bắt nguồn từ Euler, người năm 1737 đã thấy rằng tổng các nghịch đảo của các số nguyên tố phân kỳ. Chứng minh ngắn mà bài tập đi theo là của Paul Erdős (1938), và đó là một trong các chứng minh được tập hợp trong [@aigner2018, Chapter 1].

## Đi tiếp từ đây

Chương 12 biến phép so sánh của @fig:ser-harmonic-integral thành tiêu chuẩn tích phân, so sánh một chuỗi với một tích phân suy rộng. Chương 14 nghiên cứu các chuỗi có số hạng là hàm số, và hỏi khi nào tổng của các hàm liên tục là hàm liên tục. Chương 15 xây dựng các chuỗi lũy thừa $\sum a_n x^n$ và hỏi chúng hội tụ với những $x$ nào; tiêu chuẩn tỉ số và tiêu chuẩn căn của @sec:series-ratio-root cho câu trả lời, đó là bán kính hội tụ. Chương 16 định nghĩa $\exp$, $\sin$ và $\cos$ bằng chuỗi lũy thừa, chứng minh $E(x)E(y) = E(x + y)$ bằng @thm:cauchy-product như ở @ex:ser-cauchy-exp, và chứng minh các tổng $\ln 2$ và $\pi/4$ mà chương này chỉ trích dẫn. Các cận sai số của @alg:series-sum và của tiêu chuẩn Leibniz trở lại ở Chương 13 và ở mọi nơi mà một chương trình tính một hàm từ chuỗi của nó.

## Sách khác

[@abbott2015, Chapter 2] trình bày chuỗi cùng với dãy, và mục đầu tiên của sách mở đầu bằng chuỗi sắp xếp lại của chuỗi điều hòa đan dấu như một lời cảnh báo. [@rudin1976, Chapter 3] ngắn hơn và phát biểu tiêu chuẩn căn và tiêu chuẩn tỉ số bằng giới hạn trên, nên chúng áp dụng được ngay cả khi các giới hạn của chương này không tồn tại. [@knopp1990] là một cuốn sách kinh điển lớn về chuỗi, với nhiều tiêu chuẩn và ví dụ hơn hẳn. [@hairer2008, Chapter III] kể lịch sử của chuỗi cùng với các tính toán gốc của Euler và Cauchy.
