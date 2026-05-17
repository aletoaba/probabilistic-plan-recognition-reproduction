(define (problem bw-problem)
  (:domain blocksworld)

  (:objects a b c)

  (:init
    (ontable a)
    (ontable b)
    (ontable c)
    (clear a)
    (clear b)
    (clear c)
    (handempty)
  )

  (:goal
    (and
      (on a b)
      (on b c)
    )
  )


(:metric minimize (total-cost))

)