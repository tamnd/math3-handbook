---
title: Hai cách chứng minh tính phi mâu thuẫn
source: content/F7-type-theory/13-strength/01-tstr-ways.md
source_hash: "039b13a3"
translator: agent
reviewed_by: ""
---

Một lý thuyết kiểu có một kiểu rỗng $\bot$ là phi mâu thuẫn khi không hạng thức đóng nào có kiểu $\bot$. Qua tương ứng Curry-Howard, một hạng thức như vậy là một chứng minh của mệnh đề sai. Mục này đưa ra hai phương pháp chứng minh tính phi mâu thuẫn, và lý do mỗi phương pháp cần một lý thuyết mạnh hơn.

## Tính phi mâu thuẫn tương đối

Định lý thứ hai của Gödel giới hạn mọi chứng minh tính phi mâu thuẫn. Với một lý thuyết $T$ có một tập tiên đề quyết định được, F2 đã viết $\mathrm{Con}_T$ cho câu của số học nói rằng $T$ không suy dẫn ra $0 = 1$.

Một lý thuyết $T$ là **phi mâu thuẫn tương đối** với một lý thuyết $S$, hay phi mâu thuẫn so với $S$, khi số học Peano chứng minh $\mathrm{Con}_S \to \mathrm{Con}_T$. Khi đó một mâu thuẫn trong $T$ sẽ cho, bằng một phép tính, một mâu thuẫn trong $S$. **Độ mạnh phi mâu thuẫn** của một lý thuyết sắp thứ tự các lý thuyết theo quan hệ này. $S$ mạnh ít nhất bằng $T$ khi $T$ phi mâu thuẫn tương đối với $S$, và hai lý thuyết phi mâu thuẫn ngang nhau khi mỗi lý thuyết phi mâu thuẫn tương đối với lý thuyết kia. $S$ mạnh hơn $T$ khi $S$ chứng minh $\mathrm{Con}_T$.

::: proposition prop:tstr-second-incompleteness (Một chứng minh tính phi mâu thuẫn cần nhiều hơn) {lean="none: Mathlib không có định lý bất toàn thứ hai"}
Cho $T$ là một lý thuyết phi mâu thuẫn có một tập tiên đề quyết định được và diễn giải được số học Peano. Nếu một lý thuyết $S$ chứng minh $\mathrm{Con}_T$, thì $T$ không chứng minh mọi câu của số học mà $S$ chứng minh. Nói riêng, $T$ không chứng minh $\mathrm{Con}_T$.
:::

::: proof
Nếu $T$ chứng minh mọi câu của số học mà $S$ chứng minh, thì $T$ sẽ chứng minh $\mathrm{Con}_T$. Điều này mâu thuẫn với @thm:inc-second. Như với $\mathsf{PA}_2$ ở Chương 6, định lý áp dụng cho $T$ thông qua phép diễn giải số học của nó, vì các điều kiện suy dẫn được đúng với mọi $T$ như vậy.
:::

## Chuẩn hóa và mô hình

@fig:tstr-two-ways cho thấy hai phương pháp.

::: figure fig:tstr-two-ways {fig=f7-tstr-two-ways width=1.0}
Hai cách chứng minh rằng không hạng thức đóng nào có kiểu $\bot$. Bên trái, bằng chuẩn hóa: một hạng thức đóng sẽ rút gọn về một hạng thức chuẩn tắc đóng có kiểu $\bot$, và hình dạng của các hạng thức chuẩn tắc đóng loại trừ điều đó. Bên phải, bằng một mô hình: hạng thức sẽ có một giá trị trong tập diễn giải $\bot$, và tập này rỗng. Bên dưới mỗi phương pháp là một ví dụ và lý thuyết mà trong đó chứng minh của nó được viết.
:::

Phương pháp thứ nhất dùng các dạng chuẩn tắc. Chương 3 đã chứng minh rằng phép tính có kiểu đơn giản không có hạng thức đóng nào có kiểu $\bot$ (@prop:cuho-consistency), và Chương 6 đã chứng minh điều tương tự cho Hệ F (@thm:girsn-consistency). Định lý tiếp theo là dạng chung của các chứng minh này.

::: theorem thm:tstr-normalization-consistency (Tính phi mâu thuẫn từ chuẩn hóa)
Cho $T$ là một lý thuyết kiểu có một kiểu quy nạp $\bot$ không có hàm tạo nào. Giả sử rằng:

1. mọi hạng thức đóng có kiểu đều rút gọn về một dạng chuẩn tắc;
2. phép rút gọn bảo toàn kiểu (tính bảo toàn kiểu qua rút gọn);
3. một hạng thức chuẩn tắc đóng có kiểu là một kiểu quy nạp thì có một hàm tạo ở đầu.

Khi đó không hạng thức đóng nào có kiểu $\bot$.
:::

::: proof
Cho $t$ là một hạng thức đóng có kiểu $\bot$. Theo điều kiện 1, $t$ rút gọn về một dạng chuẩn tắc $t'$, và $t'$ đóng, vì phép rút gọn không thêm biến tự do nào. Theo điều kiện 2, $t'$ có kiểu $\bot$. Theo điều kiện 3, đầu của $t'$ là một hàm tạo của $\bot$. Không có hàm tạo nào như vậy, nên không có $t$ nào như vậy.
:::

::: lean thm:tstr-normalization-consistency
:::

Phương pháp thứ hai dùng một mô hình. Nó diễn giải mỗi kiểu là một tập hợp và mỗi hạng thức đóng là một phần tử của tập của kiểu của nó, sao cho các quy tắc được thỏa mãn. Nó diễn giải $\bot$ là tập rỗng. Khi đó một hạng thức đóng có kiểu $\bot$ sẽ là một phần tử của $\emptyset$. @sec:tstr-set-model dựng các mô hình như vậy.

## Mỗi phương pháp tốn những gì

Theo @prop:tstr-second-incompleteness, mỗi phương pháp cần một lý thuyết $S$ chứng minh được nhiều hơn $T$. Với chuẩn hóa, cái giá nằm ở điều kiện 1. Số học Peano không chứng minh được rằng mọi hạng thức của Hệ T đều chuẩn hóa, vì Hệ T định nghĩa đúng các hàm mà số học Peano chứng minh được là toàn phần (@thm:indt-system-t-pa). Số học bậc hai không chứng minh được rằng mọi hạng thức của Hệ F đều chuẩn hóa (@thm:girsn-unprovable). Với một mô hình, cái giá nằm ở các tập hợp mà các vũ trụ cần. @sec:tstr-strength chỉ ra rằng mô hình tập hợp của Lean cần các bản số không đạt tới được, những bản số mà ZFC không chứng minh được là tồn tại.

::: check chk:tstr-ways
1. Vì sao lý thuyết kiểu $T$ không thể là lý thuyết $S$ mà trong đó chứng minh của @thm:tstr-normalization-consistency được viết?
2. Một lý thuyết $S$ chứng minh $\mathrm{Con}_T$. $T$ có nhất thiết phi mâu thuẫn tương đối với $S$ không?
:::
