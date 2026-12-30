---
title: '$\sqrt{2}$ có phải là một phân số không?'
source: content/S12-geometry-and-transformations/08-root-two/index.md
source_hash: "888227ce"
translator: agent
reviewed_by: ""
---

Một viên gạch lát nền là một hình vuông có cạnh 1 m. Một người thợ muốn biết độ dài đường chéo của nó. @fig:irr-opening vẽ viên gạch, đường chéo của nó, và một cây thước có vạch chia ở mỗi phần mười mét. Đường chéo kết thúc giữa 1.4 m và 1.5 m. Với một cây thước tốt hơn, nó kết thúc giữa 1.41 m và 1.42 m. Có cây thước nào có một vạch đúng ở điểm cuối của đường chéo không? Một vạch như vậy là một phân số của mét, nên câu hỏi là: độ dài đường chéo có phải là một phân số không?

::: figure fig:irr-opening {fig=s12-irr-opening width=0.6}
Một viên gạch hình vuông có cạnh 1 m và đường chéo của nó. Đường chéo dài hơn một cạnh và ngắn hơn hai cạnh. Trên thước, nó kết thúc giữa các vạch 1.4 và 1.5.
:::

Trong chương này, bạn thấy rằng độ dài đường chéo là $\sqrt{2}$ mét. Sau đó bạn tìm một phân số bằng $\sqrt{2}$, và bạn tìm được những phân số rất gần, nhưng không có phân số nào đúng bằng. Một cuộc tìm kiếm không thể chỉ ra rằng không có phân số nào đúng, nên tiếp theo bạn đọc một chứng minh. Chứng minh cho thấy không có cây thước nào, dù vạch chia mịn đến đâu, có một vạch tại $\sqrt{2}$. Cuối chương, bạn đặt các số như vậy lên trục số, và bạn gặp các số thực.

::: note {for=teachers}
Chương này chứng minh rằng $\sqrt{2}$ không phải là một phân số. Đây là một trong những chứng minh phản chứng đầu tiên mà phần lớn người học đọc, nên chương phát biểu phương pháp bằng lời trước khi dùng nó. Chứng minh chỉ dùng số chẵn, số lẻ và phân số tối giản. Một chứng minh thứ hai bằng các hình vuông, và một chứng minh thứ ba bằng các thừa số nguyên tố, cho thấy cùng sự kiện từ những phía khác. Chứng minh thứ ba cho kết quả tổng quát: với một số tự nhiên $n$, căn $\sqrt{n}$ hoặc là một số tự nhiên hoặc là số vô tỉ. Người học thường nghĩ rằng một số có nhiều chữ số thập phân trên máy tính là số vô tỉ, hoặc mọi số vô tỉ đều là một căn. Mục cuối trả lời cả hai lỗi này. Kodaira [@kodaira1992b] trình bày số vô tỉ ở lớp 9 của chương trình Nhật Bản.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích vì sao đường chéo của một hình vuông cạnh 1 có độ dài $\sqrt{2}$;
- tìm các phân số rất gần $\sqrt{2}$, và giải thích vì sao một cuộc tìm kiếm không thể chứng minh rằng không có phân số nào bằng nó;
- trình bày chứng minh rằng $\sqrt{2}$ không phải là một phân số, và giải thích từng bước;
- quyết định căn của một số tự nhiên là số tự nhiên hay số vô tỉ, bằng các thừa số nguyên tố của nó;
- đặt $\sqrt{2}$ lên trục số bằng compa, và chia các số thành số hữu tỉ và số vô tỉ.

## Những gì bạn cần

Bạn cần [[square-root|căn bậc hai]] từ Chương 7 (@sec:sqr-roots): $\sqrt{a}$ là số bằng 0 hoặc dương có bình phương bằng $a$. Bạn cần [[rational-number-on-line|số hữu tỉ]], thương của hai số nguyên, và [[simplest-form|phân số tối giản]]. Bạn cần [[factorization-into-primes|phân tích ra thừa số nguyên tố]] một số tự nhiên, và sự kiện rằng nó giống nhau trong mọi cây thừa số. Bạn cũng cần [[repeating-decimal|số thập phân vô hạn tuần hoàn]]: dạng thập phân của một phân số hoặc dừng lại hoặc lặp lại.
