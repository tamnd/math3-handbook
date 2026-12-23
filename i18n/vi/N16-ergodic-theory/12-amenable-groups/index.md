---
title: "Tác động của các nhóm amenable và dãy Følner"
source: content/N16-ergodic-theory/12-amenable-groups/index.md
source_hash: "f8291538"
translator: agent
reviewed_by: ""
---

Một ánh xạ có trước và có sau. Hai ánh xạ giao hoán cho một lưới các thời điểm, và một nhóm lớn hơn cho một tập các thời điểm không có thứ tự tự nhiên nào. Ta còn lấy được trung bình theo thời gian không? Ta lấy được nếu nhóm có các tập hữu hạn với biên nhỏ. Trong @fig:flr-opening chỉ có các hình vuông có tính chất này. Những nhóm nào có các tập như vậy, và những định lý nào đúng cho các tác động của chúng?

::: figure fig:flr-opening {fig=n16-flr-opening width=0.95 panels=2}
Các điểm rời khỏi tập khi ta đi một bước. Trái: một hình vuông cạnh $8$ trong lưới, được dịch $1$ sang phải. Ở đó có $8$ trong $64$ điểm rời khỏi. Phải: các từ có không quá $3$ chữ cái trong nhóm tự do, được nhân với chữ cái $a$. Ở đó có $27$ trong $53$ điểm rời khỏi.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm các dãy Følner, và chứng minh rằng ba định nghĩa của nhóm amenable tương đương với nhau;
- quyết định với nhiều nhóm xem chúng có là amenable hay không;
- tìm các độ đo bất biến và chứng minh định lý ergodic trung bình cho các tác động của các nhóm amenable;
- chứng minh định lý từng điểm cho các hình lập phương của $\mathbb{Z}^d$, và chỉ ra một dãy khoảng mà với nó định lý sai;
- tính toán với tác động Ledrappier và với các hình cầu của một nhóm.

## Kiến thức cần có

Bạn cần các Chương 1, 3 và 5, trước hết là định lý ergodic trung bình (@thm:bkh-von-neumann), và @lem:wmx-pi-dense từ Chương 4. Từ N6 bạn cần nghịch lý Banach-Tarski (@def:riem-paradoxical), bổ đề phủ Vitali (@thm:ldiff-vitali-lemma) và định lý Riesz về các độ đo (@thm:rmk-riesz). Từ N7 bạn cần các giới hạn Banach (@thm:hahn-banach-limit-exists) và phép tách ngặt (@thm:hahn-separation-strict). Từ P1 bạn cần các bổ đề Borel-Cantelli (@thm:borel-cantelli-second), và từ P3 bạn cần kỳ vọng có điều kiện (@thm:cexp-l2-projection). Phần cuối của @sec:flr-beyond dùng entropy của Chương 8.

Các nhóm đều đếm được. Với $g \in \Gamma$ và $F, K \subseteq \Gamma$ ta viết $gF = \{ gx : x \in F \}$, $FK = \{ xy : x \in F, y \in K \}$ và $F^{-1} = \{ x^{-1} : x \in F \}$. Số điểm của $F$ là $\lvert F \rvert$. Các khoảng như $[0, n)$ nghĩa là các tập số nguyên.
