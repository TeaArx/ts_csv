import api from './axios'

export interface OrderPayload {
  last_name: string
  first_name: string
  phone: string
  email?: string
  comment?: string
}

export const OrderService = {
  submit(data: OrderPayload) {
    return api.post('order/submit/', data)
  },
}
