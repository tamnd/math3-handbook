---
title: "Toán học Hy Lạp: bộ Elements của Euclid, tính vô ước và phương pháp vét cạn"
source: content/F12-history-of-mathematics/03-greek-mathematics/index.md
source_hash: "80639d09"
translator: agent
reviewed_by: ""
---

Ở Chương 2, trên một tấm đất sét, ta đã thấy đường chéo của một hình vuông được cho bằng $1;24,51,10$ lần cạnh (@sec:meso-ybc7289). Các nhà hình học Hy Lạp đặt một câu hỏi sắc hơn. Có một độ dài nào đặt vừa khít một số nguyên lần vào cạnh và cũng đặt vừa khít một số nguyên lần vào đường chéo không? Họ đã chứng minh rằng không có độ dài nào như thế. Chương này theo dõi ba điều đã nảy sinh từ chứng minh đó. Đó là một lý thuyết tỉ số không cần độ đo chung, phương pháp vét cạn cho diện tích, và trật tự của các định nghĩa, tiên đề và chứng minh trong bộ Elements của Euclid. @fig:eucl-descent cho thấy bước đầu tiên của chứng minh, ở đó một hình vuông cho một hình vuông nhỏ hơn với cùng bài toán.

::: figure fig:eucl-descent {fig=f12-eucl-descent width=0.55}
Hình vuông $ABCD$ và đường chéo $AC$ của nó. Điểm $E$ trên $AC$ có $AE = AB$, và $EF$ vuông góc với $AC$. Khi đó $BF = FE = EC$, và hình vuông tô màu $CEFG$ có cạnh $EC = AC - AB$ và đường chéo $CF = 2AB - AC$. Theo ghi chú của Heath về Elements X.2 [@heath1908, vol. III, pp. 19-20].
:::

## Mục tiêu

Sau chương này bạn có thể:

1. chứng minh rằng cạnh và đường chéo của một hình vuông là vô ước, và tính anthyphairesis của hai độ dài;
2. phát biểu định nghĩa tỉ số bằng nhau trong Elements V và so sánh nó với một lát cắt Dedekind;
3. chứng minh một định lý của Euclid bằng phương pháp vét cạn, và nói dạng hiện đại của nó mất đi điều gì;
4. đọc một mệnh đề của Quyển II như nguồn của nó phát biểu, và trình bày cả hai phía của cuộc tranh luận về “đại số hình học”;
5. kể các truyền thuyết của chương này cùng các nguồn cổ nhất của chúng, và nêu tên các kết quả đã giải quyết ba bài toán cổ điển.

## Kiến thức cần có

Bạn cần [[irrational-number|số vô tỉ]] (@thm:no-rational-square-two) và [[euclidean-algorithm|thuật toán Euclid]] (@thm:euclid-algorithm) từ F1. Từ N1 bạn cần [[dedekind-cut|lát cắt Dedekind]] (@def:reals-dedekind-cut) và căn bậc $n$ (@thm:reals-nth-root), và từ G2 bạn cần [[archimedes-axiom|tiên đề Archimedes]] (@def:hax-archimedes). Các cuốn sách phổ thông cho [[pythagorean-theorem|định lý Pythagore]] (@thm:pyth-theorem), [[parallel-postulate|tiên đề song song]] và [[parabola|parabol]]. @sec:eucl-problems dẫn A5 về [[constructible-number|số dựng được]] (@thm:rcc-wantzel). Từ Chương 1, bạn cần @sec:srcm-restatement và @sec:srcm-legends.
