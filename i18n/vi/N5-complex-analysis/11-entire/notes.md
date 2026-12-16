---
title: Ghi chú
source: content/N5-complex-analysis/11-entire/notes.md
source_hash: "7f5964ca"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euler viết ra tích $\sin \pi z = \pi z \prod (1 - z^2/n^2)$ trong cuốn Introductio năm 1748 [@euler1748]. Ông lập luận rằng một hàm có các không điểm này là một đa thức bậc vô hạn. Từ tích đó ông đọc ra $\sum 1/n^2 = \pi^2/6$ và các tổng khác của lũy thừa chẵn. Lập luận của ông không loại trừ một thừa số không có không điểm, chẳng hạn $e^{z}$, và một chứng minh rằng thừa số đó bằng $1$ đến sau.

Weierstrass đưa ra chứng minh đó ở dạng tổng quát trong công trình năm 1876 của ông [@weierstrass1876]. Ông dựng một hàm nguyên với các không điểm cho trước bất kỳ từ các thừa số $E_p$, và ông chứng tỏ rằng mỗi hàm nguyên là một tích như vậy nhân với $e^{g}$. Năm 1884 Gösta Mittag-Leffler, một học trò của Weierstrass, làm điều tương tự cho các cực điểm và phần chính của một hàm phân hình [@mittagleffler1884].

Jacques Hadamard nghiên cứu mối liên hệ giữa tốc độ tăng của một hàm nguyên và các không điểm của nó năm 1893 [@hadamard1893]. Mục tiêu của ông là hàm zeta của Riemann, và định lý của ông về thừa số $e^{g}$ là một bước tới định lý số nguyên tố năm 1896. Johan Jensen công bố công thức của ông năm 1899 [@jensen1899]. Wilhelm Blaschke tìm ra điều kiện $\sum (1 - |a_n|) < \infty$ năm 1915, trong một bài báo về các dãy hàm chỉnh hình bị chặn [@blaschke1915].

## Đi tiếp từ đây

Chương 12 viết $1/\Gamma$ thành một tích Weierstrass giống $1$, bằng $e^{\gamma z}$ nhân với hàm $G$ của @exr:ent-gamma-preview, với hằng số Euler $\gamma$. Điều này cho công thức phản xạ từ tích của hàm sin. Trong N1, Chapter 12, tích Wallis dẫn tới công thức Stirling, và @sec:ent-sine cho tích đó một chứng minh thứ hai. Trong D2, tích ba Jacobi viết một chuỗi theta thành một tích vô hạn, và nói đơn giản, nó đếm các phân hoạch bằng một tích cùng loại. Các tích Blaschke là khởi đầu của lý thuyết không gian Hardy trong N7, nơi mỗi hàm chỉnh hình bị chặn trên đĩa là một tích Blaschke nhân với một hàm không có không điểm. Trong T3, hàm zeta là một tích trên các số nguyên tố, và định lý Hadamard viết $\zeta$ thành một tích trên các không điểm của nó. Chương 13 dùng chuỗi của @exr:ent-mittag-leffler-proof để dựng hàm Weierstrass $\wp$.

## Sách khác

[@ahlfors1979, Chapter 5] trình bày tích vô hạn, các định lý Weierstrass và Mittag-Leffler, công thức Jensen và định lý Hadamard theo cùng thứ tự như ở đây. [@steinshakarchi2003, Chapter 5] chứng minh công thức Jensen trước và dùng nó để chứng minh định lý Hadamard. [@titchmarsh1939, Chapter 8] trình bày đầy đủ về cấp của các hàm nguyên, cùng với bổ đề Borel và Carathéodory.
