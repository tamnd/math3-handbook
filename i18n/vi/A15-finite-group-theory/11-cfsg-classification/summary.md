---
title: "Tóm tắt"
source: content/A15-finite-group-theory/11-cfsg-classification/summary.md
source_hash: "27ab94bf"
translator: agent
reviewed_by: ""
---

- *Định lý phân loại*: mọi nhóm đơn hữu hạn là nhóm cyclic cấp nguyên tố, nhóm thay phiên với $n \ge 5$, nhóm kiểu Lie, hoặc một trong 26 nhóm sporadic (@thm:cfsg-classification). Ở đây định lý được phát biểu và không được chứng minh.
- Có 56 nhóm đơn không abel với cấp nhỏ hơn 1000000, và chúng có 55 cấp. Năm nhóm trong số đó là nhóm sporadic (Mục 11.1).
- *Thêm một điểm*: cho $G$ là $k$-bắc cầu trên $X$ với $k \ge 2$, và cho $h$ gửi $\infty$ tới $x \in X$. Nếu $h^2 \in G$, $h$ chuẩn hóa $G_x$, và $(gh)^3 \in G$ với một $g \in G$ nào đó mà $gx \ne x$, thì $\langle G, h \rangle$ là $(k + 1)$-bắc cầu, và $G$ là nhóm con ổn định của $\infty$ (@lem:cfsg-extension).
- Năm nhóm Mathieu là nhóm đơn. $M_{11}$ là 4-bắc cầu chính xác, và $M_{12}$ là 5-bắc cầu chính xác. $M_{22}$, $M_{23}$ và $M_{24}$ lớn lên từ $\mathrm{PSL}_3(4)$ (@thm:cfsg-mathieu).
- *Brauer và Fowler*: nếu $u$ là một phép đối hợp của một nhóm đơn hữu hạn $G$ và $m = |C_G(u)|$, thì $|G| \le (m^2 - 1)!$ (@thm:cfsg-brauer-fowler). Vậy với mỗi nhóm hữu hạn $H$, chỉ có một số hữu hạn nhóm đơn hữu hạn có một phép đối hợp với tâm hóa tử đẳng cấu với $H$ (@cor:cfsg-finitely-many).
- Chứng minh thứ nhất chia các nhóm theo cấp, 2-hạng (2-rank), kiểu thành phần và kiểu đặc số 2 (@def:cfsg-types). Trường hợp lớn cuối cùng của nó, các nhóm tựa mảnh (quasithin), được khép lại vào năm 2004. Một chứng minh thứ hai đang ra mắt theo từng tập (Mục 11.5).
- Hai mươi nhóm sporadic là thương của các nhóm con của nhóm Quái vật (Monster). Sáu nhóm kia là các nhóm ngoài lề (pariah) (@thm:cfsg-sporadic-table).
- Nếu hai phần tử sinh ra mỗi nhóm đơn hữu hạn, thì một nhóm hữu hạn giải được khi và chỉ khi hai phần tử bất kỳ của nó sinh ra một nhóm giải được (@thm:cfsg-two-generated).
- Định lý phân loại được dùng trong chứng minh các giả thuyết Ore, McKay và Frobenius và giả thuyết chiều cao không (Mục 11.8).
- Cấp gọi được tên một nhóm đơn hữu hạn, trừ $A_8$ và $\mathrm{PSL}_3(4)$ và trừ các cặp $\mathrm{P}\Omega_{2m+1}(q)$, $\mathrm{PSp}_{2m}(q)$ với $m \ge 3$ và $q$ lẻ (@thm:cfsg-orders, @alg:cfsg-recognize).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G^{+}$ | một mở rộng bắc cầu của $G$ | @def:cfsg-transitive-extension |
| $\infty_1$, $\infty_2$, $\infty_3$ | các điểm được thêm vào trong hai dây chuyền | 11.3 |
| $M_9$, $M_{10}$ | hai nhóm đầu tiên của dây chuyền nhỏ, có cấp 72 và 720 | 11.3 |
| $M_{11}$, $M_{12}$, $M_{22}$, $M_{23}$, $M_{24}$ | các nhóm Mathieu | @thm:cfsg-mathieu |
| $t$, $m$ | số phép đối hợp của $G$, và cấp của $C_G(u)$ với một phép đối hợp $u$ | 11.4 |
| $b(x)$ | số các cặp $(u, v)$ các phép đối hợp với $uv = x$ | @lem:cfsg-pairs |
| $e(G)$ | hạng lớn nhất của một $p$-nhóm abel sơ cấp, với một số nguyên tố lẻ $p$, trong một nhóm con 2-địa phương của $G$ | 11.5 |
| $M$ | nhóm Quái vật | 11.6 |
