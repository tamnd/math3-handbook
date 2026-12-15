---
title: Hàm số học
source: content/T1-elementary-number-theory/05-arithmetic-functions/index.md
source_hash: "62b5c330"
translator: agent
reviewed_by: ""
---

Một số có bao nhiêu ước? Số nguyên tố 97 có hai ước, 96 có mười hai, và 60 cũng có mười hai. @fig:arf-opening cho thấy số ước $\tau(n)$ với $n \leq 100$. Các cột nhảy lên xuống mà không theo quy luật nào nhìn thấy được. Tuy vậy, số ước dễ tính từ phân tích ra thừa số nguyên tố của $n$, và trung bình của nó trên $n \leq x$ tăng như $\log x$.

::: figure fig:arf-opening {fig=t1-arf-opening width=0.9}
Số ước $\tau(n)$ với $n \leq 100$. Các số nguyên tố có $\tau(n) = 2$. Các cột màu cam là các kỷ lục, tức là các $n$ có nhiều ước hơn mọi số nhỏ hơn: $1, 2, 4, 6, 12, 24, 36, 48, 60$.
:::

Các hàm như $\tau(n)$, tổng các ước $\sigma(n)$ và hàm Euler $\varphi(n)$ là các hàm số học. Phần lớn các hàm hữu ích là nhân tính: các giá trị tại lũy thừa nguyên tố xác định chúng. Chương này nghiên cứu các hàm đó bằng một công cụ duy nhất, tích chập Dirichlet. Nó biến các tổng trên các ước thành một phép nhân các hàm, và nghịch đảo của nó là hàm Möbius $\mu$. Với công cụ này, ta chứng minh công thức của Euclid và Euler cho các số hoàn hảo chẵn, đếm các đa thức bất khả quy mỗi bậc modulo $p$, và ước lượng tổng của $\tau(n)$ và của $\varphi(n)$ với $n \leq x$.

## Mục tiêu

Sau chương này, bạn có thể:

- tính $\tau$, $\sigma$, $\varphi$, $\mu$, $\omega$, $\Omega$, $\lambda$ và $\Lambda$ từ phân tích ra thừa số nguyên tố của $n$;
- nhận biết một hàm là nhân tính hay nhân tính hoàn toàn, và dùng các giá trị tại lũy thừa nguyên tố;
- chứng minh rằng các số hoàn hảo chẵn chính là các số $2^{p-1}(2^p - 1)$ với $2^p - 1$ là số nguyên tố;
- tính tích Dirichlet và nghịch đảo, và đảo ngược một tổng trên các ước bằng hàm Möbius;
- đếm các vòng cổ không có đối xứng quay, và các đa thức bất khả quy bậc $n$ modulo $p$;
- chặn tổng của $\tau(n)$ và của $\varphi(n)$ với $n \leq x$ bằng các hằng số tường minh, và giải thích vì sao hai số nguyên ngẫu nhiên nguyên tố cùng nhau với xác suất $6/\pi^2$.

## Kiến thức cần có

Từ F1, bạn cần [[divides|tính chia hết]], [[prime|các số nguyên tố]], [[fundamental-theorem-of-arithmetic|định lý cơ bản của số học]] cùng các ước của @prop:pc-divisors, các số [[coprime|nguyên tố cùng nhau]] và [[euler-phi|hàm phi Euler]] cùng @prop:pc-phi-multiplicative. Từ Chương 2, bạn cần tổng $\sum_{d \mid n} \varphi(d) = n$ (@thm:ord-sum-phi). @sec:arf-averages dùng tích phân của $1/t$, chuỗi $\sum 1/n^2 = \pi^2/6$, và tích của các chuỗi hội tụ tuyệt đối. Đây là các sự kiện ở phổ thông và trong N1; ta phát biểu mỗi sự kiện ở chỗ dùng nó.
