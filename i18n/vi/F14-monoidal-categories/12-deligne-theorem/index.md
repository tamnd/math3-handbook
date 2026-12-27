---
title: "Định lý Deligne về phạm trù tensor trong đặc số không"
source: content/F14-monoidal-categories/12-deligne-theorem/index.md
source_hash: "123bf6bb"
translator: agent
reviewed_by: ""
---

Chương 11 bắt đầu từ một phạm trù và một hàm tử đến các không gian vectơ, rồi tìm ra một nhóm. Nếu không ai cho ta hàm tử ấy thì ta nói được gì? Có phép thử nào trên phạm trù cho biết phạm trù ấy có đến từ một nhóm hay không?

::: figure fig:dlgn-cycles {fig=f14-dlgn-cycles width=0.95}
Hai hoán vị của bốn bản sao của một vật $X$. Khi ta khép các sợi lại, hoán vị thứ nhất cho ta hai vòng khép kín và hoán vị thứ hai cho ta ba vòng khép kín. Mỗi vòng có giá trị $t = \dim X$. Vậy các vết là $t^2$ và $t^3$.
:::

Các nhóm đối xứng cho ta phép thử ấy. Trong một phạm trù đối xứng, nhóm $S_n$ tác động lên $X^{\otimes n}$, và các đặc trưng của nhóm này cắt lũy thừa ấy thành nhiều mảnh. Số chiều của mỗi mảnh là một đa thức theo $t = \dim X$. Ta chứng minh công thức này bằng một phép đếm: các vòng trong @fig:dlgn-cycles chính là các chu trình của hoán vị.

Sau đó ta hỏi các lũy thừa $X^{\otimes n}$ tăng nhanh đến mức nào. Định lý Deligne nói rằng trong đặc số 0, tăng chậm là điều kiện duy nhất, nếu ta cho phép dùng các siêu không gian vectơ. Ta chứng minh những phần của con đường này chỉ cần đến tập sách này và A8. Các phần còn lại được phát biểu kèm theo nguồn.

Có những phạm trù không qua được phép thử. Trong một phạm trù như thế, có một vật hành xử như một biểu diễn hoán vị với $\frac{1}{2}$ điểm. Ta dựng phạm trù ấy từ các hình vẽ. Trong đặc số $p$, phép thử này là không đủ, và một phạm trù mới với phương trình $X^2 = 1 + X$ cho thấy vì sao. Theo những gì ta biết, câu hỏi tổng quát cho đặc số $p$ vẫn còn mở vào cuối năm 2026. Mục cuối nói về những gì đã biết.

## Mục tiêu

Sau chương này bạn có thể:

- tính vết của một hoán vị trên một lũy thừa tensor, và tính số chiều của mỗi hàm tử Schur;
- chỉ ra rằng nếu không có hàm tử Schur nào triệt tiêu một vật thì các lũy thừa của vật ấy tăng nhanh;
- phát biểu định lý Deligne với đầy đủ các giả thiết, và nói được một siêu nhóm là gì;
- hợp thành các biểu đồ phân hoạch, và so sánh chúng với các biểu diễn của $S_n$;
- tìm các cấu xạ không đáng kể của một phạm trù, và chứng minh rằng thương theo các cấu xạ ấy là nửa đơn.

## Kiến thức cần có

Từ tập sách này bạn cần tác động của $S_n$ lên các lũy thừa tensor (@cor:brcr-symmetric-coherence), vết trong các phạm trù cầu (@def:rgpv-spherical, @prop:rgpv-trace-rules), bao Karoubi (@prop:cody-linear) và định lý chính của Chương 11 (@thm:tnag-deligne-milne). Từ A8 bạn cần các môđun Specht, quy tắc rẽ nhánh và công thức độ dài móc (@thm:ytab-irreducible, @thm:ytab-branching, @thm:ytab-hook-length).
