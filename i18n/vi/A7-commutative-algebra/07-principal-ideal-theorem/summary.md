---
title: "Tóm tắt"
source: content/A7-commutative-algebra/07-principal-ideal-theorem/summary.md
source_hash: "d63ca620"
translator: agent
reviewed_by: ""
---

- Một iđêan nằm trong hợp của hữu hạn iđêan nguyên tố thì nằm trong một trong số chúng (@prop:kpit-avoidance). Không thể thay các iđêan nguyên tố bởi các iđêan tùy ý (@exr:kpit-avoidance-fails).
- Độ cao của một iđêan là độ cao nhỏ nhất của một iđêan nguyên tố chứa nó, và cũng là độ cao nhỏ nhất của một iđêan nguyên tố tối tiểu trên nó (@def:kpit-ideal-height). Với mọi iđêan thực sự, $\operatorname{ht}(I) + \dim A/I \le \dim A$ (@prop:kpit-height-dim), và đẳng thức xảy ra trong các miền afin.
- Trong một vành Noether, một iđêan nguyên tố tối tiểu trên một iđêan chính có độ cao không quá $1$ (@thm:kpit-principal). Chứng minh chuyển sang một vành địa phương, dùng độ dài hữu hạn của $A/(x)$, và chứng tỏ các lũy thừa ký hiệu của một iđêan nguyên tố nhỏ hơn thì dừng. Trong một miền Noether, mọi iđêan nguyên tố tối tiểu trên một phần tử khác không và không khả nghịch đều có độ cao $1$ (@prop:kpit-principal-prime).
- Trong một vành Noether, một iđêan nguyên tố tối tiểu trên một iđêan có $n$ phần tử sinh thì có độ cao không quá $n$ (@thm:kpit-height). Vậy một vành địa phương Noether thỏa mãn $\dim A \le \dim_k \mathfrak{m}/\mathfrak{m}^2$, và mọi iđêan nguyên tố của một vành Noether có độ cao hữu hạn (@cor:kpit-local-finite).
- Ngược lại, một iđêan nguyên tố có độ cao $n$ trong một vành Noether là tối tiểu trên $n$ phần tử nào đó, được chọn lần lượt từng phần tử bằng tính tránh nguyên tố (@thm:kpit-converse). Một vành địa phương Noether có chiều $d$ có $d$ phần tử sao cho căn của iđêan mà chúng sinh ra là iđêan tối đại.
- Một miền Noether là miền phân tích duy nhất khi và chỉ khi mọi iđêan nguyên tố có độ cao $1$ đều là iđêan chính (@prop:kpit-ufd). Với một vành Noether, $\dim A[x] = \dim A + 1$ (@thm:kpit-polynomial).
- Iđêan của đường bậc ba xoắn là nguyên tố, có độ cao $2$ và cần ba phần tử sinh (@prop:kpit-twisted-cubic). Trên một trường đóng đại số, hai phương trình xác định nó nếu chỉ xét đến căn (@sec:kpit-examples). Vành của Nagata là Noether và có chiều vô hạn (@exr:kpit-nagata).
- Với một đồng cấu địa phương giữa các vành địa phương Noether, $\dim B \le \dim A + \dim B/\mathfrak{m}B$ (@prop:kpit-fibre-dimension). Bất đẳng thức có thể ngặt (@ex:kpit-blow-up).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{ht}(I)$ | độ cao của một iđêan $I$, tức độ cao nhỏ nhất của một iđêan nguyên tố chứa nó | @sec:kpit-avoidance |
