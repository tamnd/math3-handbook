---
title: "Định lý iđêan chính Krull"
source: content/A7-commutative-algebra/07-principal-ideal-theorem/index.md
source_hash: "02385c18"
translator: agent
reviewed_by: ""
---

Một phương trình trong không gian xác định một mặt, và hai phương trình xác định một đường cong. Đường bậc ba xoắn là một đường cong, thế nhưng iđêan của nó cần ba phần tử sinh. Hai mặt bậc hai chứa nó, nhưng hai mặt này còn có chung một đường thẳng (@fig:kpit-opening). Chương này so sánh hai số gắn với một iđêan: iđêan cần bao nhiêu phần tử sinh, và nó hạ số chiều xuống bao nhiêu. Số thứ hai là độ cao.

::: figure fig:kpit-opening {fig=a7-kpit-opening width=0.8}
Đường bậc ba xoắn trong bản đồ $w = 1$, ở đó nó là đường cong $(z^3, z^2, z)$. Hai mặt bậc hai $xz = y^2$ và $y = z^2$ đều chứa nó. Chúng còn có chung đường thẳng $y = z = 0$, vẽ bằng nét đứt, nên riêng hai trong ba phương trình không xác định được đường bậc ba.
:::

Định lý iđêan chính Krull nói rằng trong một vành Noether, một iđêan nguyên tố tối tiểu trên một phần tử có độ cao không quá $1$. Định lý độ cao của ông mở rộng điều này cho $n$ phần tử và độ cao không quá $n$, và một định lý đảo cho thấy chặn này đạt được. Từ đó suy ra mọi vành địa phương Noether có chiều hữu hạn, và suy ra chiều của vành đa thức $A[x]$. Các định lý này cũng cho một tiêu chuẩn phân tích duy nhất bằng các iđêan nguyên tố có độ cao $1$, và một chặn cho chiều của một thớ. Ví dụ của Nagata cho thấy bản thân một vành Noether có thể có chiều vô hạn.

## Mục tiêu

Sau chương này, bạn có thể:

- dùng tính tránh nguyên tố để tìm một phần tử của một iđêan nằm ngoài hữu hạn iđêan nguyên tố;
- tính độ cao của một iđêan từ các iđêan nguyên tố tối tiểu của nó, và so sánh nó với chiều của vành thương;
- chứng minh định lý iđêan chính bằng lũy thừa ký hiệu và độ dài, và chứng minh định lý độ cao bằng quy nạp;
- chặn chiều của một vành địa phương Noether bởi số phần tử sinh của iđêan tối đại của nó;
- chọn từng phần tử sinh một sao cho một iđêan nguyên tố có độ cao $n$ là tối tiểu trên $n$ phần tử;
- chứng minh $\dim A[x] = \dim A + 1$ với một vành Noether $A$, và kiểm tra tính phân tích duy nhất bằng các iđêan nguyên tố có độ cao $1$;
- chứng tỏ đường bậc ba xoắn có độ cao $2$ và cần ba phần tử sinh, và chặn chiều của một vành trên một vành địa phương bởi thớ của nó.

## Kiến thức cần có

Từ A4 bạn cần [[noetherian-ring|vành Noether]] cùng [[hilbert-basis-theorem|định lý cơ sở Hilbert]] (Chương 11), và [[unique-factorization-domain|miền phân tích duy nhất]] (Chương 4). Từ A6 bạn cần [[nakayama-lemma|bổ đề Nakayama]] và [[module-length|độ dài]] (Chương 9 và 12). Từ cuốn sách này bạn cần [[prime-height|độ cao của iđêan nguyên tố]], [[krull-dimension|chiều Krull]] và [[minimal-prime-ideal|iđêan nguyên tố tối tiểu]] (Chương 1). Bạn cũng cần [[ring-localization|địa phương hóa]] và [[ring-map-fibre|thớ]] (Chương 2), và các vành Artin (Chương 3). Các chứng minh còn dùng [[symbolic-power|lũy thừa ký hiệu]] (Chương 4), [[integral-extension|mở rộng nguyên]] (Chương 5), và chiều của các đại số afin (Chương 6).
