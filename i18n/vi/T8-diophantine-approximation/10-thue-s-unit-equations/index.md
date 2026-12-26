---
title: "Phương trình Thue và phương trình phần tử S-khả nghịch"
source: content/T8-diophantine-approximation/10-thue-s-unit-equations/index.md
source_hash: "d3ed62bf"
translator: agent
reviewed_by: ""
---

Một đường hypebol như $x^2 - 2y^2 = 1$ có thể chứa vô hạn điểm dàn. Một đường cong bậc ba như $x^3 + x^2y - 2xy^2 - y^3 = 1$ chỉ chứa chín điểm (@fig:dsun-pell).

::: figure fig:dsun-pell {fig=t8-dsun-pell width=0.9}
Trái: đường hypebol $x^2 - 2y^2 = 1$ với các điểm dàn của nó có $\lvert x\rvert \leq 17$. Phải: đường cong bậc ba theo cùng tỉ lệ, với chín điểm dàn của nó.
:::

Định lý Thue về xấp xỉ cho tính hữu hạn. Các dạng tuyến tính của các lôgarit cho một cận của các nghiệm, và một phép rút gọn tìm ra tất cả chúng. Phương trình $x + y = 1$ trong các phần tử $S$-khả nghịch đứng sau nhiều kết quả như vậy, và định lý không gian con mở rộng nó.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh rằng một phương trình Thue có hữu hạn nghiệm, và nói khi nào một dạng nhận một giá trị vô hạn lần;
- biến một nghiệm lớn thành một dạng tuyến tính nhỏ của các lôgarit, và giải trọn vẹn một phương trình bậc ba;
- dùng các xấp xỉ Padé để có một cận tường minh cho $\lvert\sqrt[3]2 - p/q\rvert$;
- chứng minh rằng $x + y = 1$ có hữu hạn nghiệm trong các phần tử $S$-khả nghịch;
- áp dụng điều này cho các dãy truy hồi và các điểm nguyên, và nói giả thuyết abc sẽ cho điều gì.

## Kiến thức cần có

Bạn cần định lý về các phần tử khả nghịch của T2 (@thm:unth-dirichlet, @thm:unth-s-units), và từ Chương 6 là các cận cho dạng tuyến tính và phép rút gọn (@thm:dbak-matveev, @lem:dbak-reduction). Bạn cần định lý Thue từ Chương 7 (@thm:dsie-thue) và định lý không gian con với nhiều chỗ từ Chương 9 (@thm:dsub-p-adic).
