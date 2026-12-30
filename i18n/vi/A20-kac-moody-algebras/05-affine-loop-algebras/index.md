---
title: "Đại số afin như mở rộng tâm của đại số vòng"
source: content/A20-kac-moody-algebras/05-affine-loop-algebras/index.md
source_hash: "45fc4441"
translator: agent
reviewed_by: ""
---

Chương 2 định nghĩa các đại số Kac-Moody afin bằng phần tử sinh và hệ thức. Chương này dựng các đại số không xoắn từ một đại số Lie đơn hữu hạn chiều: lấy các đa thức Laurent nhận giá trị trong đại số ấy, rồi thêm một phần tử tâm và một phép suy dẫn. Một phép xoắn bởi một tự đẳng cấu cho một kiểu xoắn.

::: figure fig:afla-opening {fig=a20-afla-opening width=0.9}
Các vectơ cơ sở $t^n e$, $t^n h$, $t^n f$ của các vòng trong $\mathfrak{sl}_2$ với $|n| \le 3$. Cột là lũy thừa $n$ của $t$, và hàng là trị riêng của $\tfrac12 \operatorname{ad} h$. Các chấm đặc là $e_1 = e$, $f_1 = f$, $e_0 = tf$ và $f_0 = t^{-1}e$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- mô tả các mở rộng tâm của một đại số Lie bằng các 2-đối chu trình, và tìm mọi 2-đối chu trình của một đại số vòng;
- dựng đại số afin $\hat{\mathfrak{g}}$ kiểu $X^{(1)}$ từ một đại số đơn kiểu $X$, và chứng minh rằng nó là một đại số Kac-Moody;
- tìm các nghiệm, các bội, dạng chuẩn hóa, các trọng cơ bản và $\rho$ của $\hat{\mathfrak{g}}$;
- dựng đại số kiểu $A_2^{(2)}$ từ một phép xoắn của $\mathfrak{sl}_3$;
- chứng minh rằng một tích tensor của các môđun lấy giá trị tại các điểm phân biệt là bất khả quy.

## Kiến thức cần có

Từ Chương 1 bạn cần các nhãn và các đối nhãn (@def:gcmx-marks) và các ma trận không xoắn (@prop:gcmx-highest-root). Từ Chương 2 bạn cần thể hiện (@def:kmal-realization), tâm (@prop:kmal-centre) và cách nhận diện $\mathfrak{g}(A)$ (@prop:kmal-recognition). Từ Chương 3 bạn cần dạng bất biến chuẩn (@thm:ivbf-form), dạng chuẩn hóa (@def:ivbf-normalized) và vectơ Weyl (@def:ivbf-weyl-vector). Từ A9 bạn cần [[simple-lie-algebra|các đại số Lie đơn]], [[invariant-bilinear-form|các dạng bất biến]], [[highest-root|nghiệm cao nhất]] (@def:dynk-highest-root), bổ đề thứ nhất của Whitehead (@prop:ssla-whitehead) và [[fundamental-weight|các trọng cơ bản]]. Từ A6 bạn cần [[schur-lemma|bổ đề Schur]] (@prop:ssm-schur-closed).
