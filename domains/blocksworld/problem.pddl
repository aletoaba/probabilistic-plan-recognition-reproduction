(define (problem simple-blocks)
  (:domain blocksworld)

  (:objects
    a
  )

  (:init
    (ontable a)
    (clear a)
    (handempty)
  )

  (:goal
    (holding a)
  )
)