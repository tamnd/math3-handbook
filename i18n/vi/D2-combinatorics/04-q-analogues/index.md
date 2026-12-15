---
title: Các q-tương tự và hệ số nhị thức Gauss
source: content/D2-combinatorics/04-q-analogues/index.md
source_hash: "eba6fefc"
translator: agent
reviewed_by: ""
---

Có sáu từ gồm hai số không và hai số một. @fig:qan-opening vẽ mỗi từ thành một đường gồm các bước đi lên và sang phải, và tô màu các ô của hình vuông nằm phía trên đường. Các diện tích là $0, 1, 2, 2, 3, 4$. Gộp chúng vào một đa thức, ta được $1 + q + 2q^2 + q^3 + q^4$. Tại $q = 1$ đa thức này bằng $6 = \binom{4}{2}$. Đa thức là một phép đếm tinh hơn con số: nó nhớ diện tích của từng đường.

::: figure fig:qan-opening {fig=d2-qan-opening width=1.0}
Sáu đường đi trên lưới từ góc dưới trái đến góc trên phải của một hình vuông $2 \times 2$, xếp theo số ô nằm phía trên chúng, các ô này được tô màu. Dưới mỗi đường là từ của nó, với một bước sang phải cho số 1 và một bước đi lên cho số 0. Các diện tích là $0, 1, 2, 2, 3, 4$.
:::

Cùng đa thức đó còn đếm hai thứ khác. Tại $q = 2$ nó cho $1 + 2 + 8 + 8 + 16 = 35$, và $35$ là số mặt phẳng đi qua gốc trong không gian các vectơ độ dài 4 có các thành phần 0 và 1, cộng theo modulo 2. Tại $q = 3$ nó cho $130$, số mặt phẳng như vậy trên các số nguyên modulo 3. Chương này giải thích vì sao một đa thức vừa đếm các đường theo diện tích vừa đếm các không gian con của một không gian trên một trường hữu hạn.

Các đa thức này là các hệ số nhị thức Gauss. Mỗi hệ số là một $q$-tương tự của một hệ số nhị thức: một đa thức theo $q$ trở thành hệ số nhị thức tại $q = 1$. Ta dựng chúng từ các $q$-số nguyên $1 + q + \dots + q^{n-1}$ và các $q$-giai thừa, mà Chương 3 đã gặp dưới dạng đa thức nghịch thế của các hoán vị. Chúng thỏa mãn hai quy tắc kiểu Pascal, đếm các phân hoạch trong một hộp, và khai triển một tích trong định lý $q$-nhị thức của Cauchy. Trên trường $\mathbb{F}_p$ chúng đếm các không gian con, và $q$-giai thừa đếm các xích không gian con. Mục cuối gom các sự kiện này thành một từ điển chuyển các mệnh đề về tập hợp thành các mệnh đề về không gian vectơ.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính các $q$-số nguyên, $q$-giai thừa và hệ số nhị thức Gauss, bằng thương của chúng và bằng các quy tắc $q$-Pascal;
- đếm các nghịch thế của các từ gồm số không và số một, các phân hoạch trong một hộp và các đường đi trên lưới theo diện tích, bằng các hệ số nhị thức Gauss;
- chứng minh đẳng thức $q$-Vandermonde bằng cách cắt một đường;
- đếm các cơ sở có thứ tự, các ma trận khả nghịch và các không gian con của mỗi số chiều của $\mathbb{F}_p^n$, và ghép các không gian con với các phân hoạch qua dạng bậc thang rút gọn;
- chứng minh định lý $q$-nhị thức theo hai cách, và suy ra hai tích vô hạn của Euler;
- đếm các xích tối đại của không gian con, và chuyển qua lại giữa các mệnh đề về tập hợp và về không gian con.

## Kiến thức cần có

Từ F1 bạn cần [[binomial-coefficient|hệ số nhị thức]] và [[pascal-triangle|tam giác Pascal]] (Chương 7) và [[hasse-diagram|biểu đồ Hasse]] của một thứ tự bộ phận (Chương 6). Từ D1 bạn cần [[lattice-path|đường đi trên lưới]] và [[vandermonde-identity|đẳng thức Vandermonde]] (Chương 3), [[integer-partition|phân hoạch số nguyên]] và [[formal-power-series|chuỗi lũy thừa hình thức]] (Chương 7), và [[conjugate-partition|phân hoạch liên hợp]] (Chương 8). Từ A1 bạn cần [[reduced-echelon-form|dạng bậc thang rút gọn]] (Chương 2), [[field|trường]] (Chương 4) và [[basis|cơ sở]] và [[dimension|số chiều]] (Chương 5). Từ Chương 3 bạn cần [[inversion-of-permutation|các nghịch thế]] của một hoán vị và đa thức sinh của chúng.
